"""Offline vault checks and reproducible topic graph. Requires Python 3.9+."""
import argparse
import csv
import datetime
from html import escape
import math
from pathlib import Path
import re
import textwrap
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
WIKI = ROOT / "wiki"
GRAPH = ROOT / "assets/wiki-graph.svg"
TYPES = set("concept table class data-entity process module howto source-summary answer index".split())
LEARN = r"https://learn\.microsoft\.com/[a-z]{2}-[a-z]{2}/[\w./%~-]+(?:\?[\w=&.%~-]+)?(?:#[\w.-]+)?"
WIKILINK = r"\[\[([^\]#|]+)(?:[#|][^\]]*)?\]\]"


def metadata(path, text, errors):
    """Parse the vault's scalar keys and single-line YAML sources list."""
    name = path.stem
    front = re.match(r"\A---\n(.*?)\n---\n", text, re.S)
    fields = dict(re.findall(r"^([\w-]+):[ \t]*(.+)$", front[1], re.M)) if front else {}
    kind = fields.get("type")
    if kind not in TYPES or (kind == "index") != (name == "index"):
        errors.append(f"{name}: missing or invalid type")
    try:
        datetime.date.fromisoformat(fields.get("updated", ""))
    except ValueError:
        errors.append(f"{name}: missing or invalid updated date")
    if name == "index":
        return kind, set()
    if not fields.get("module", "").strip():
        errors.append(f"{name}: missing module")
    raw = fields.get("sources", "")
    try:
        if not raw.startswith("[") or not raw.endswith("]"):
            raise ValueError
        values = next(csv.reader([raw[1:-1]], skipinitialspace=True, strict=True))
        if not values:
            raise ValueError
    except (ValueError, csv.Error):
        errors.append(f"{name}: missing or malformed sources list")
        return kind, set()
    for item in values:
        if re.fullmatch(LEARN, item):
            if "?" in item and f'"{item}"' not in raw:
                errors.append(f"{name}: quote URL with query string")
            continue
        target = (ROOT / item).resolve()
        if not (item.startswith("raw/") and target.is_relative_to(ROOT / "raw")
                and target.is_file() and not target.name.startswith("_")):
            errors.append(f"{name}: invalid source {item!r}")
    return kind, set(values)


def draw(groups, edges, titles):
    """Draw topics as neurons on a brain outline and links as nerve fibres."""
    palette = ("#4fd1b5", "#6ea8ff", "#ff8f6b", "#b794f6", "#4cc3f0", "#f5bf4f")
    width, mid, half, step, top = 1400, 700, 292, 39, 158
    # Fill the lighter hemisphere first. Each group also needs a heading row.
    sides = [[], []]
    for i, (group, items) in enumerate(groups):
        side = min(sides, key=len)
        side.append((None, group, palette[i % len(palette)]))
        side.extend((n, titles[n], palette[i % len(palette)]) for n in items)
    rows = max(map(len, sides))
    cy, tall = top + (rows - 1) * step / 2, (rows - 1) * step / 2 + 58
    height = int(cy + tall + 74)

    def edge_x(sign, y, scale=1.0):
        """Return the outline's x at y, with rounded folds like a cortex."""
        t = min(1, abs(y - cy) / (tall * scale))
        reach = (1 - t ** 2.5) ** (1 / 2.5)
        fold = 20 * abs(math.sin((y - cy) / 41 + (1 - scale) * 11))
        return mid + sign * (16 + reach * (half * scale - 8 + fold))

    def trace(sign, y0, y1, scale=1.0):
        count = max(2, int((y1 - y0) / 4))
        ys = [y0 + (y1 - y0) * k / count for k in range(count + 1)]
        if y0 <= cy - tall * scale:  # sample the round ends more densely
            ys = [cy - tall * scale * math.cos(math.pi * k / 260) for k in range(261)]
        return "M" + "L".join(f"{edge_x(sign, y, scale):.1f} {y:.1f}" for y in ys)

    degree = {n: sum(n in e for e in edges) for n in titles}
    nodes, shell, dots, labels, defs, fibres, pulses = {}, [], [], [], [], [], []
    for side, sign in zip(sides, (-1, 1)):
        outline = trace(sign, cy - tall, cy + tall)
        ys = [cy + tall * (1 - k / 60) for k in range(1, 60)]
        fissure = "".join(f"L{mid + sign * 9 + 5 * math.sin(y / 23) * math.sin(math.pi * k / 60):.1f} {y:.1f}" for k, y in enumerate(ys, 1))
        shell.append(f'<path d="{outline}{fissure}Z" fill="url(#lobe)" stroke="#5f78bd" stroke-width="2.5" stroke-linejoin="round"/>')
        for scale in (.87, .74, .6, .46, .31):
            shell.append(f'<path d="{trace(sign, cy - tall*scale, cy + tall*scale, scale)}" fill="none" stroke="#8ea6e8" stroke-opacity=".13" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/>')
        anchor = "end" if sign < 0 else "start"
        first = cy - (len(side) - 1) * step / 2
        heads = [i for i, row in enumerate(side) if row[0] is None] + [len(side)]
        for a, b in zip(heads, heads[1:]):
            d = trace(sign, first + a * step - 5, first + (b - 1) * step + 13)
            shell.append(f'<path d="{d}" fill="none" stroke="{side[a][2]}" stroke-width="5" stroke-linecap="round"/>')
        for i, (n, title, color) in enumerate(side):
            y = first + i * step
            x = edge_x(sign, y)
            if n is None:
                labels.append(f'<text x="{x+sign*24:.1f}" y="{y+6:.1f}" text-anchor="{anchor}" font-size="16" font-weight="700" letter-spacing="1.6" fill="{color}">{escape(title.upper())}</text>')
                continue
            r = 5 + min(degree[n], 9) * .75
            nodes[n] = x, y, color, sign
            dots.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r*2.1:.1f}" fill="{color}" fill-opacity=".2"/><circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{color}" stroke="#0b1020" stroke-width="2"/>')
            # Wrap long titles so every label keeps the same readable size.
            parts = textwrap.wrap(title, 33)
            for row, part in enumerate(parts):
                base = y + 6 + (row - (len(parts) - 1) / 2) * 19
                labels.append(f'<text x="{x+sign*24:.1f}" y="{base:.1f}" text-anchor="{anchor}" font-size="19" fill="#e8edfb">{escape(part)}</text>')
    for i, (a, b) in enumerate(sorted(edges)):
        x, y, c, s = nodes[a]
        u, v, d, q = nodes[b]
        # Same-side links bend inward with distance. Others cross the middle.
        pull = min(235, 45 + abs(y - v) * .42)
        p1, p2 = (x - s * pull, u - q * pull) if s == q else (mid + s * 40, mid + q * 40)
        stroke = c
        if c != d:
            stroke = f"url(#f{i})"
            defs.append(f'<linearGradient id="f{i}" gradientUnits="userSpaceOnUse" x1="{x:.0f}" y1="{y:.0f}" x2="{u:.0f}" y2="{v:.0f}"><stop stop-color="{c}"/><stop offset="1" stop-color="{d}"/></linearGradient>')
        path = f"M{x:.1f} {y:.1f}C{p1:.1f} {y:.1f} {p2:.1f} {v:.1f} {u:.1f} {v:.1f}"
        fibres.append(f'<path d="{path}" stroke="{stroke}"/>')
        if i % 5 == 0:
            pulses.append(f'<circle r="3.4" fill="#fff" opacity="0"><animateMotion dur="9s" begin="{i*.11:.2f}s" repeatCount="indefinite" calcMode="linear" keyPoints="0;1;1" keyTimes="0;.35;1" path="{path}"/><animate attributeName="opacity" dur="9s" begin="{i*.11:.2f}s" repeatCount="indefinite" values="0;.95;.95;0;0" keyTimes="0;.04;.3;.35;1"/></circle>')
    return "\n".join([
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img">',
        f'<title>D365 F&amp;O Brain: {len(nodes)} topics joined by {len(edges)} links</title>',
        '<style>@media (prefers-reduced-motion: reduce) { .pulses { display: none } }</style>',
        '<defs><radialGradient id="bg" cx=".5" cy=".52" r=".7"><stop stop-color="#1a2445"/><stop offset="1" stop-color="#0b1020"/></radialGradient>',
        '<radialGradient id="lobe"><stop stop-color="#34467f"/><stop offset="1" stop-color="#1a2447"/></radialGradient>',
        *defs, '</defs>',
        f'<rect width="{width}" height="{height}" rx="22" fill="url(#bg)"/>',
        '<g font-family="Segoe UI, Inter, Helvetica Neue, Arial, sans-serif">',
        '<text x="44" y="62" font-size="34" font-weight="700" fill="#fff">D365 F&amp;O Brain</text>',
        f'<text x="{width-44}" y="60" text-anchor="end" font-size="21" fill="#a9b8e0">{len(nodes)} topics, {len(edges)} links</text>',
        *shell, '<g fill="none" stroke-opacity=".62" stroke-width="1.9">', *fibres, '</g>',
        '<g class="pulses">', *pulses, '</g>', *dots, *labels,
        f'<text x="{mid}" y="{height-26}" text-anchor="middle" font-size="17" fill="#a9b8e0">Each fibre joins two pages that link to each other. Bigger neurons have more links.</text>',
        '</g>', '</svg>', ''])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--graph", action="store_true", help="rewrite SVG after checks pass")
    args = parser.parse_args()
    errors, files, refs, links, titles, summaries = [], {}, {}, {}, {}, set()
    paths = sorted(WIKI.rglob("*.md"))
    for path in paths:
        name = path.stem
        if name in files or not re.fullmatch("[a-z0-9]+(-[a-z0-9]+)*", name):
            errors.append(f"{path}: duplicate or invalid slug")
        text = path.read_text(encoding="utf-8")
        files[name] = path
        kind, refs[name] = metadata(path, text, errors)
        if kind == "source-summary":
            summaries.add(name)
        if text.count(chr(96)*3) % 2:
            errors.append(f"{name}: unbalanced fences")
        heading = re.search("^# (.+)$", text, re.M)
        if not heading:
            errors.append(f"{name}: missing heading")
        titles[name] = heading[1] if heading else name
        for url in re.findall(r"\]\((https://learn\.microsoft\.com/[^)]+)\)", text):
            if url not in refs[name]:
                errors.append(f"{name}: body citation absent from sources: {url}")
    if "index" not in files:
        errors.append("missing wiki index")
    topics = set(files) - summaries - {"index"}
    other = sorted(ROOT.glob("*.md"))
    for folder in ("output", "cases"):
        other.extend(sorted((ROOT / folder).rglob("*.md")))
    fence = chr(96) * 3
    for path in paths + other:
        body = re.sub(rf"~~~.*?~~~|{fence}.*?{fence}", "", path.read_text(encoding="utf-8"), flags=re.S)
        targets = {Path(x).name.removesuffix(".md") for x in re.findall(WIKILINK, body)}
        for target in sorted(targets - files.keys()):
            if path.name == "CLAUDE.md" and target in {"links", "double brackets"}:
                continue  # literal wikilink syntax in the original instructions
            errors.append(f"{path.name}: broken wikilink {target}")
        if path in paths:
            links[path.stem] = targets & files.keys()
        for href in re.findall(r"\]\(([^)\s]+)\)", body):
            local = unquote(href.split("#")[0])
            if local and "://" not in local and not (path.parent / local).exists():
                if args.graph and (path.parent / local).resolve() == GRAPH:
                    continue
                errors.append(f"{path.name}: missing local file {local}")
    edges = set()
    for n in sorted(set(files) - {"index"}):
        if n not in links.get("index", set()):
            errors.append(f"{n}: absent from index")
        peers = links[n] - {"index", n}
        if not peers & topics or not any(n in links[t] for t in topics - {n}):
            errors.append(f"{n}: orphan or no inbound/outbound topic link")
        for k in sorted(peers):
            if n not in links[k]:
                errors.append(f"{n}: missing backlink from {k}")
            if n in topics and k in topics:
                edges.add(tuple(sorted((n, k))))
        if n in topics:
            covered = set().union(*(refs[k] for k in peers & summaries))
            for url in sorted(refs[n] - covered):
                errors.append(f"{n}: source lacks linked summary {url}")
    urls = {u for values in refs.values() for u in values if u.startswith("https:")}
    if not errors:
        groups, remaining = [], topics.copy()
        for k in sorted(summaries):
            if k.startswith("learn-"):
                items = sorted(links[k] & remaining)
                if items:
                    groups.append((titles[k].split(" · ")[-1], items))
                    remaining.difference_update(items)
        if remaining:
            groups.append(("Other topics", sorted(remaining)))
        svg = draw(groups, edges, titles)
        if args.graph:
            GRAPH.write_text(svg, encoding="utf-8")
        elif not GRAPH.exists() or GRAPH.read_text(encoding="utf-8") != svg:
            errors.append("stale graph, run python3 tools/audit.py --graph")
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"OK: {len(topics)} topics, {len(summaries)} summaries, {len(edges)} topic pairs, {len(urls)} distinct Learn URLs (offline)")


if __name__ == "__main__":
    main()

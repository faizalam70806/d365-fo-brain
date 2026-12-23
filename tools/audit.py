"""Offline vault checks and reproducible topic graph. Requires Python 3.9+."""
import argparse
import csv
import datetime
from html import escape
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
    """Pack reading groups in two columns and draw each topic pair once."""
    palette = ("#11685d", "#315ca0", "#a64627", "#674393", "#126789", "#85500d")
    nodes, labels, lines = {}, [], []
    heights = [100, 100]
    for i, (group, items) in enumerate(groups):
        side = heights.index(min(heights))
        x, color = (420 if side == 0 else 860), palette[i % len(palette)]
        anchor = "end" if side == 0 else "start"
        tx = x + (16 if side else -16)
        y = heights[side]
        labels.append(f'<text x="{tx}" y="{y}" text-anchor="{anchor}" fill="{color}" font-size="16" font-weight="bold">{escape(group.upper())}</text>')
        for n in items:
            y += 31
            nodes[n] = x, y, color
            labels.append(f'<circle cx="{x}" cy="{y}" r="5" fill="{color}"/>')
            # Wrap long titles so every label keeps the same readable size.
            for row, part in enumerate(textwrap.wrap(titles[n], 38)):
                y += 20 if row else 0
                labels.append(f'<text x="{tx}" y="{y+5}" text-anchor="{anchor}" font-size="17" fill="#182b40">{escape(part)}</text>')
        heights[side] = y + 55
    for a, b in sorted(edges):
        x, y, c = nodes[a]
        u, v, _ = nodes[b]
        if x == u:
            dx = min(245, 30 + abs(y-v)*0.35) * (1 if x == 420 else -1)
            p, q = int(x+dx), int(u+dx)
        else:
            p = q = 640
            c = "#647b99"
        lines.append(f'<path d="M{x} {y} C{p} {y} {q} {v} {u} {v}" stroke="{c}"/>')
    height = max(heights)
    return "\n".join([
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 {height}" width="1280" height="{height}">',
        '<title>D365 F&amp;O Brain topic connections</title>',
        '<rect width="100%" height="100%" fill="#f7f9fc"/>',
        '<g font-family="DejaVu Sans, sans-serif">',
        '<text x="40" y="47" font-size="27" font-weight="bold" fill="#182b40">D365 F&amp;O Brain</text>',
        f'<text x="1240" y="46" text-anchor="end" font-size="18" fill="#405777">{len(nodes)} topics  /  {len(edges)} linked pairs</text>',
        '<g fill="none" stroke-opacity=".44" stroke-width="1.5">', *lines,
        '</g>', *labels, '</g>', '</svg>', ''])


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

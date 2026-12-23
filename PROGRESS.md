# Phase 2 handoff · updated 2026-12-23

Base `566960f`. Use [the index](wiki/index.md) for a page inventory,
[the roadmap](output/learning-roadmap.md) to study and
[AGENTS.md](AGENTS.md) to continue.

| Area | Completed | Evidence still needed |
| --- | --- | --- |
| Original wiki | Reviewed all ten seed topics and brought them to the page contract. Replaced unsupported example signatures and menu paths with sourced examples or narrower guidance. | Recheck version-sensitive guidance on the target release. |
| Expansion | 11 X++ and UI topics, 7 frameworks, 13 business and finance topics, 3 architecture and lifecycle topics | Compile teaching snippets and record actual failures in an authorized sandbox. |
| Provenance | Retrieved 76 distinct Microsoft Learn article URLs, including two archived Query API references. Six thematic summaries link each source to topics. | Confirm Query and QueryRun signatures on the target build. No eligible raw notes existed at audit time. |
| Study | Ten new resources including seven labs and 38 interview questions | Capture recall scores and sanitized observations after practice. |
| Project | [Three source studies](cases/vendor-delivery.md) at `10aad315` | Native build, sync, deployment, SysTest and acceptance matrix remain pending. |

## Validation scope

Run `python3 tools/audit.py` with Python 3.9 or later. It checks the
vault's front matter convention, source URL form and linked summaries,
raw references, filenames, wikilinks, reciprocal links, topic isolation,
index coverage, relative file links and SVG freshness. It checks the
single-line source array convention used here. It is an offline structural
check, with no HTTP requests, full YAML parser, claim verification,
Mermaid engine or X++ compiler. Use `--graph` to refresh the graph from
topic pairs. Index and summary hubs are excluded. The original PNG is historical.

## Phase 2 verification record

- 2026-12-23: offline audit passed for 44 topics, six source summaries and
  81 linked topic pairs. The rebuilt SVG was rendered and inspected. The
  two new Mermaid blocks rendered correctly on GitHub.
- 2026-12-19: independent YAML check covered the 40 topic and six source
  headers of that date. All 11 Mermaid blocks parsed with Mermaid 11.
- Temporary-copy tests detected missing metadata, invalid sources, missing summaries, broken wiki and file links, an absent backlink, isolation and a stale graph.
- No native F&O execution or scheduling was performed.

## Phase 3 queue

1. Compile the read-only buffer and query examples in a matching developer
   environment. Record versions and expected versus observed output.
2. Trace a standalone SysOperation controller in foreground and scheduled
   execution. Add a tested parameter contract and retry lab.
3. Complete the vendor project's native acceptance matrix with restricted
   users, concurrent scans, rendered report and read-only entity tests.
4. Recheck cloud administration guidance and report extension options
   against the actual deployment.

Items 1 to 4 need an authorized F&O environment and stay pending.

Done on 2026-12-23: [inventory dimensions](wiki/inventory-dimensions.md),
[inventory costing](wiki/inventory-costing.md),
[posting profiles](wiki/posting-profiles.md) and
[period close](wiki/period-close.md).

Done on 2026-12-24: interview questions 31 to 38 and
[paper lab 7](output/hands-on-labs.md) for those four topics.

## Next without an environment

1. Expand one small cluster from Learn: standard cost and variances,
   sales tax posting, or bank reconciliation.
2. Add the first eligible note to `raw/` and run the ingest workflow.

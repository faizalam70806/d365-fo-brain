# D365 F&O Brain

**A self-building knowledge base for learning Microsoft Dynamics 365
Finance & Operations, X++ and SQL — written by Claude Code, browsed in
Obsidian.**

I save what I learn into `raw/`. Claude reads it, writes linked wiki
pages, and answers my questions from that wiki only. The vault grows a
little every day, and the graph shows how D365 concepts connect.

Built on Andrej Karpathy's "LLM Wiki" pattern.

## Phase 2 · learn by tracing a transaction

Open the [wiki index](wiki/index.md) for 40 topics and six Microsoft
Learn reading guides. Start with the [roadmap](output/learning-roadmap.md)
or follow a [partial receipt](wiki/product-receipts.md) into
[invoice matching](wiki/accounts-payable.md) and
[payment](wiki/vendor-payment-journals.md).

[![Topic connections drawn from reciprocal wiki links](assets/wiki-graph.svg)](assets/wiki-graph.svg)

The graph shows topic links once per pair. The index and source summaries
are navigation aids and are excluded. Open the folder as an Obsidian
vault for interactive backlinks. GitHub readers can use the **read**
links in the index.

## Practice library

- [X++ developer cheat sheet](output/xpp-developer-cheat-sheet.md)
- [SQL to X++ comparison guide](output/sql-to-xpp.md)
- [D365 F&O technical interview bank](output/interview-bank.md)
- [Technical vocabulary glossary](output/technical-glossary.md)
- [Common errors and troubleshooting](output/troubleshooting.md)
- [X++ debugging checklist](output/debugging-checklist.md)
- [ERP business process reference](output/erp-process-reference.md)
- [Progressive hands-on labs](output/hands-on-labs.md)
- [Learning roadmap](output/learning-roadmap.md)
- [Revision and active recall workbook](output/revision-workbook.md)
- [Original extensibility cheat sheet](output/xpp-extensibility-cheat-sheet.md)

[Vendor delivery code studies](cases/vendor-delivery.md) follow a PO button,
exception scan, security grants, report and OData entity in a separate
public project. Its offline checks passed. Native compilation and runtime
verification remain pending. All teaching snippets are untested.

## Continue with any coding agent

Read [AGENTS.md](AGENTS.md) for eight manual workflows and
[progress](PROGRESS.md) for open evidence. Run `python3 tools/audit.py`
from the root. Add `--graph` to rebuild the SVG after changing links.
The default check is offline. See the [changelog](CHANGELOG.md).

## How it works

| Folder | What's in it | Who writes it |
| :--- | :--- | :--- |
| `raw/` | Sources: my notes, doc excerpts, transcripts, X++ labs | Me (read-only for agents) |
| `wiki/` | One linked page per concept, process, table or class | Claude or another agent |
| `output/` | Cheat sheets, explainers, weekly reviews, post drafts | Agents, from `wiki/` only |
| `CLAUDE.md` | The rulebook Claude loads every session | Me + Claude |
| `.claude/skills/` | Saved workflows: `ingest`, `ask`, `weekly-review`, `draft-post` | — |

The Claude-specific settings deny raw edits, removal commands and
`git push`. Other tools must follow the same boundaries. Public Learn
references can support direct expansion. Files beginning with an
underscore in raw are instructions and are skipped.

## Claude Code setup (optional)

1. Install [Claude Desktop](https://claude.com/download) (Pro or Max) and
   [Obsidian](https://obsidian.md).
2. In Obsidian: **Open folder as vault** → choose this folder.
3. In Claude's **Code** tab, pick this folder as the working folder.
4. Let Claude refine your profile:

   > Interview me one question at a time about who I am, what I'm
   > building this year, how I want you to talk to me, and what this
   > brain should help me produce. Then update the "About me", "Current
   > projects" and "How to talk to me" sections of CLAUDE.md. Keep it
   > under 200 lines.

5. Add one source to `raw/` (see `raw/_how-to-add-sources.md`), then:

   > /ingest

6. Open Obsidian's graph view.

## Claude Code daily use

| You want to… | Type |
| :--- | :--- |
| File new sources | `/ingest` |
| Ask something | `/ask How does Chain of Command differ from event handlers?` |
| Check wiki health | `/weekly-review` |
| Draft a learn-in-public post | `/draft-post` |

## Optional routines

These are manual prompts. This repository installs no timers.
Ask for ingestion when you add notes. Once a week ask for a read-only
wiki review and a dated report. Drafts stay local until you publish.

## Privacy

Use public Learn material and synthetic Contoso or USMF examples. Keep
public project observations in `cases/`. Exclude private business data,
credentials and identifying runtime logs from model inputs and commits.

## 30-day plan

- **Week 1 — build:** set up, ingest 5 sources, save 2 answers, plan reviews.
- **Week 2 — feed:** 3 sources a day, 1 question a day.
- **Week 3 — connect:** map Procure-to-Pay end to end; first cheat sheet in `output/`.
- **Week 4 — tighten:** run the review twice, merge weak pages, screenshot the graph.

## Feedback

If this setup helps you learn D365, a ⭐ helps other people find it. Spotted a mistake in a wiki page? [Open an issue](https://github.com/faizalam70806/d365-fo-brain/issues) with the page name and the correct source.

## License

[MIT](LICENSE). The wiki summarises public Microsoft Learn documentation, which keeps its own terms.

---

By Faiz Alam · [@Ryvex786](https://x.com/Ryvex786)

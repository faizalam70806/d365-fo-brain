# D365 F&O Brain

**A self-building knowledge base for learning Microsoft Dynamics 365
Finance & Operations, X++ and SQL — written by Claude Code, browsed in
Obsidian.**

I save what I learn into `raw/`. Claude reads it, writes linked wiki
pages, and answers my questions from that wiki only. The vault grows a
little every day, and the graph shows how D365 concepts connect.

Built on Andrej Karpathy's "LLM Wiki" pattern.

<img src="assets/wiki-graph.png" width="100%" alt="Link graph of the wiki so far: data entities, chain of command, extensions vs overlayering, procure to pay and six more D365 concepts connected by their cross-references">

<sub>The wiki's link graph so far, drawn from the pages' own <code>[[links]]</code>.</sub>

## What's inside so far

10 linked wiki pages, each sourced from Microsoft Learn:

- **Extensibility:** Chain of Command · Extensions vs overlayering ·
  Event handlers · Models and packages
- **Data:** Data entities · OData and data management · Financial
  dimensions · Number sequences
- **Security:** Roles, duties and privileges
- **Process:** Procure to pay (with a flow diagram)

Plus `output/xpp-extensibility-cheat-sheet.md`. Anything not yet confirmed
by a source is marked **[general knowledge]**. The list of gaps to fill
next is at the bottom of [`wiki/index.md`](wiki/index.md).

## How it works

| Folder | What's in it | Who writes it |
| :--- | :--- | :--- |
| `raw/` | Sources: my notes, doc excerpts, transcripts, X++ labs | Me (Claude never edits it) |
| `wiki/` | One linked page per concept, process, table or class | Claude |
| `output/` | Cheat sheets, explainers, weekly reviews, post drafts | Claude, from `wiki/` only |
| `CLAUDE.md` | The rulebook Claude loads every session | Me + Claude |
| `.claude/skills/` | Saved workflows: `ingest`, `ask`, `weekly-review`, `draft-post` | — |

`.claude/settings.json` **enforces** the rules: Claude is denied edits to
`raw/`, `rm`, and `git push`. Rules in `CLAUDE.md` are requests;
permissions are guarantees.

## Set up (about 20 minutes)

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

## Daily use

| You want to… | Type |
| :--- | :--- |
| File new sources | `/ingest` |
| Ask something | `/ask How does Chain of Command differ from event handlers?` |
| Check wiki health | `/weekly-review` |
| Draft a learn-in-public post | `/draft-post` |

## Autopilot (optional)

In the Code tab: **Scheduled → New task**, local, this folder.

- **nightly-ingest** (daily): *Run the ingest skill on any new files in
  raw/, then write output/daily-log.md with three lines: what you added,
  what you changed, what needs my decision.*
- **weekly-review** (Sundays): *Run the weekly-review skill.*

Local tasks only run while the app is open and the computer is awake.

## Privacy

This vault contains only public Microsoft documentation and demo data
(Contoso / USMF). No client, employer or customer data. Everything
Claude reads is sent to the model.

## 30-day plan

- **Week 1 — build:** set up, ingest 5 sources, save 2 answers, schedule tasks.
- **Week 2 — feed:** 3 sources a day, 1 question a day.
- **Week 3 — connect:** map Procure-to-Pay end to end; first cheat sheet in `output/`.
- **Week 4 — tighten:** run the review twice, merge weak pages, screenshot the graph.

## Feedback

If this setup helps you learn D365, a ⭐ helps other people find it. Spotted a mistake in a wiki page? [Open an issue](https://github.com/faizalam70806/d365-fo-brain/issues) with the page name and the correct source.

## License

[MIT](LICENSE). The wiki summarises public Microsoft Learn documentation, which keeps its own terms.

---

By Faiz Alam · [@Ryvex786](https://x.com/Ryvex786)

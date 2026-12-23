# D365 F&O Brain

**A linked knowledge base for learning Microsoft Dynamics 365 Finance &
Operations, X++ and SQL.** Each page explains one idea with a business
example, a common mistake and a recall question, and cites the public
Microsoft Learn article behind it.

<p align="center"><a href="assets/wiki-graph.svg"><img src="assets/wiki-graph.svg" width="560" alt="Brain-shaped map of 44 wiki topics in six coloured groups, with fibres joining the pages that link to each other"></a></p>

The map is drawn from the pages' own links by [a small Python script](tools/audit.py).
Select it to open it full size.

**44 topics · 6 Microsoft Learn reading guides · 11 practice files · 3 code studies**

An offline audit checks the links, sources and this map. The X++ snippets
have not been compiled or run yet. To run the audit yourself:

```bash
python3 tools/audit.py
```

| I want to… | Start here | Then |
| :--- | :--- | :--- |
| **Learn** | [Learning roadmap](output/learning-roadmap.md) | Follow a [partial receipt](wiki/product-receipts.md) into [invoice matching](wiki/accounts-payable.md) and [payment](wiki/vendor-payment-journals.md) |
| **Look up** | [Wiki index](wiki/index.md) | [Glossary](output/technical-glossary.md) or [X++ cheat sheet](output/xpp-developer-cheat-sheet.md) |
| **Practise** | [Hands-on labs](output/hands-on-labs.md) | [Interview bank](output/interview-bank.md) and [revision workbook](output/revision-workbook.md) |

## What it covers

| Area | Good first pages |
| :--- | :--- |
| X++ and data | [X++ fundamentals](wiki/xpp-fundamentals.md) · [Select and joins](wiki/select-and-joins.md) · [Tables and relations](wiki/tables-and-table-relations.md) |
| Extending the standard app | [Extensions vs overlayering](wiki/extensions-vs-overlayering.md) · [Chain of Command](wiki/chain-of-command.md) · [Event handlers](wiki/event-handlers.md) |
| Business processes | [Procure to pay](wiki/procure-to-pay.md) · [Order to cash](wiki/order-to-cash.md) · [Record to report](wiki/record-to-report.md) |
| Stock, cost and ledger | [Inventory costing](wiki/inventory-costing.md) · [Posting profiles](wiki/posting-profiles.md) · [Period close](wiki/period-close.md) |
| Integration and reports | [Data entities](wiki/data-entities.md) · [OData and data management](wiki/odata-and-data-management.md) · [SSRS reports](wiki/ssrs-reports.md) |
| Release and security | [Build and deployment](wiki/build-and-deployment.md) · [SysTest](wiki/systest-framework.md) · [Security roles](wiki/security-roles-duties-privileges.md) |

## Practice library

| Use it to | Files |
| :--- | :--- |
| **Study** | [Learning roadmap](output/learning-roadmap.md) · [Hands-on labs](output/hands-on-labs.md) · [Revision workbook](output/revision-workbook.md) · [Interview bank](output/interview-bank.md) |
| **Look up** | [X++ developer cheat sheet](output/xpp-developer-cheat-sheet.md) · [Extensibility cheat sheet](output/xpp-extensibility-cheat-sheet.md) · [SQL to X++](output/sql-to-xpp.md) · [Glossary](output/technical-glossary.md) · [Business process reference](output/erp-process-reference.md) |
| **Fix a problem** | [Troubleshooting](output/troubleshooting.md) · [Debugging checklist](output/debugging-checklist.md) |

[Vendor delivery code studies](cases/vendor-delivery.md) follow a purchase
order button, exception scan, security grants, report and OData entity in
a separate public project.

## What is verified, and what is not

- **Checked:** wiki pages cite Microsoft Learn articles, and an offline
  audit checks links, sources and the graph.
- **Not run yet:** all X++ teaching snippets are untested. The vendor
  project passed its offline checks, but its native compilation and
  runtime verification are pending.
- **Next:** see the open evidence and queue in [PROGRESS.md](PROGRESS.md)
  and past changes in the [changelog](CHANGELOG.md).

## How it works

I save what I learn into `raw/`. Sources become linked wiki pages, and
questions are answered from that wiki only. Public Learn articles can
also support a page directly. The idea comes from Andrej Karpathy's
"LLM Wiki" pattern. See [AI use](AI_USE.txt).

| Folder | What's in it | Who writes it |
| :--- | :--- | :--- |
| `raw/` | Sources: my notes, doc excerpts, transcripts, X++ labs | Me (read-only for agents) |
| `wiki/` | One linked page per concept, process, table or class | Claude or another agent |
| `output/` | Cheat sheets, explainers, weekly reviews, post drafts | Agents, from `wiki/` only |
| `cases/` | Observations from a public project, pinned to a commit | Agents |
| `CLAUDE.md` | The rulebook Claude loads every session | Me + Claude |
| `.claude/skills/` | Saved workflows: `ingest`, `ask`, `weekly-review`, `draft-post` | — |

GitHub readers can use the **read** links in the index. For interactive
backlinks, open the folder as an [Obsidian](https://obsidian.md) vault.

<details>
<summary><b>Set it up with Claude Code (optional)</b></summary>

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

5. Add one source to `raw/` (see [how to add sources](raw/_how-to-add-sources.md)),
   then type `/ingest`.
6. Open Obsidian's graph view.

The Claude settings deny raw edits, removal commands and `git push`.
Files in `raw/` that begin with an underscore are instructions and are
skipped.

</details>

<details>
<summary><b>Daily use</b></summary>

| You want to… | Type |
| :--- | :--- |
| File new sources | `/ingest` |
| Ask something | `/ask How does Chain of Command differ from event handlers?` |
| Check wiki health | `/weekly-review` |
| Draft a learn-in-public post | `/draft-post` |

These are manual prompts. The repository installs no timers. Ingest when
you add notes and ask for a read-only review once a week. Drafts stay
local until you publish them.

</details>

<details>
<summary><b>30-day plan</b></summary>

- **Week 1, build:** set up, ingest 5 sources, save 2 answers, plan reviews.
- **Week 2, feed:** 3 sources a day, 1 question a day.
- **Week 3, connect:** map Procure-to-Pay end to end; first cheat sheet in `output/`.
- **Week 4, tighten:** run the review twice, merge weak pages, screenshot the graph.

</details>

<details>
<summary><b>Continue with another coding agent</b></summary>

Read [AGENTS.md](AGENTS.md) for eight manual workflows and
[PROGRESS.md](PROGRESS.md) for open evidence. Other tools must follow the
same boundaries as Claude. The checker needs Python 3.9 or later and no
packages. Run it from the root:

```bash
python3 tools/audit.py
```

After changing links, rebuild the graph:

```bash
python3 tools/audit.py --graph
```

</details>

## Privacy

Use public Learn material and synthetic Contoso or USMF examples. Keep
public project observations in `cases/`. Exclude private business data,
credentials and identifying runtime logs from model inputs and commits.

## Feedback

If this helps you learn D365, a ⭐ helps other people find it. Spotted a
mistake in a wiki page? [Open an issue](https://github.com/faizalam70806/d365-fo-brain/issues)
with the page name and the correct source.

## License

[MIT](LICENSE). The wiki summarises public Microsoft Learn documentation,
which keeps its own terms.

---

By Faiz Alam · [@Ryvex786](https://x.com/Ryvex786)

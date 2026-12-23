# CLAUDE.md — D365 F&O Brain

You are the librarian of this vault. You read sources, build a linked wiki
from them, and answer from that wiki. Keep this file under 200 lines; put
multi-step procedures in `.claude/skills/`, not here.

## About me

- Faiz Alam (online as ryvex786), fourth-year student at ABESEC.
- Learning to be an ERP developer: Microsoft Dynamics 365 Finance &
  Operations, X++, SQL, business process automation.
- Also do data and reporting work: SQL, Python, Excel, Power BI.
- I learn in public on X and LinkedIn.

<!-- Run the "interview me" prompt in README.md to refine this section. -->

## What this vault is for

1. Understand D365 F&O end to end: how a business requirement becomes
   tables, classes, data entities and workflows.
2. Keep a reusable X++ and SQL reference I can revisit.
3. Produce study notes, cheat sheets and learn-in-public posts from what
   I've actually learned.

## Current projects

- Learning D365 F&O development (X++, data model, extensions).
- Sales Performance analytics project (Excel, Power BI, Python, SQLite).
- [Add more as they start]

## How to talk to me

- Plain, direct English. Short paragraphs, then detail if I ask.
- Explain D365 terms the first time they appear on a page.
- When unsure, say so. Never invent table names, field names, class names
  or menu paths: mark them `[unverified]` until a source in raw/ confirms.

## How this folder works

- `raw/` — sources: my notes, doc excerpts, transcripts, lab write-ups.
  **Read only. Never edit, move, rename or delete anything in raw/.**
  Files whose name starts with `_` are instructions, not sources: skip them.
- `wiki/` — pages you write and keep linked. I read, you write.
- `output/` — finished work (cheat sheets, explainers, post drafts),
  built from `wiki/` only, never from general knowledge.
- `.claude/skills/` — saved workflows: ingest, ask, weekly-review,
  draft-post.

## Wiki rules

- One idea per page. File name = page title in kebab-case
  (`chain-of-command.md`).
- Every page starts with YAML front matter:
  ```
  ---
  type: concept | table | class | data-entity | process | module | howto | source-summary | answer
  module: [e.g. Accounts payable, General ledger, Inventory, Platform]
  sources: [raw/file-name.md or https://learn.microsoft.com/..., ...]
  updated: YYYY-MM-DD
  ---
  ```
- Then: a one-line definition, the explanation, an X++ or SQL example
  when relevant, and a `## Related` list of `[[links]]`.
- Link with `[[double brackets]]` every time another page's topic is
  mentioned. Create a stub page rather than leave a link dangling.
- Every claim traces to a source listed in `sources`: a file in `raw/` or
  a public Microsoft Learn URL. If it comes from general knowledge, mark
  it `[general knowledge]` until a source confirms it.
- Keep `wiki/index.md` listing every page with one line, grouped by type.
- Source summaries go in `wiki/sources/`, named after the raw file.

## Topic map (seed — grow it as sources arrive)

- Platform: [[models-and-packages]], [[extensions-vs-overlayering]],
  [[chain-of-command]], [[event-handlers]]
- Data: [[tables-and-table-relations]], [[data-entities]],
  [[financial-dimensions]], [[number-sequences]]
- Processes: [[procure-to-pay]], [[order-to-cash]], [[record-to-report]]
- Security & workflow: [[security-roles-duties-privileges]], [[workflow-framework]]
- Integration & reporting: [[odata-and-data-management]], [[ssrs-reports]]

## Privacy

Never ingest client, employer or real customer data. Use Microsoft
public docs and Contoso / USMF demo data only. If a source looks like
confidential business data, stop and ask me.

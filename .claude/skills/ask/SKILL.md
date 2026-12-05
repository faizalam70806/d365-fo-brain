---
name: ask
description: Answer a question using only the wiki, citing pages, and optionally save the answer as a page. Use when the user asks a question about D365, X++, SQL or anything in the vault.
---

# Ask

1. Read `wiki/index.md`, then the pages relevant to the question.
2. Answer **using only wiki/**. Cite the page for each point as
   `[[page-name]]`.
3. If the wiki doesn't cover part of the question, say exactly which
   part, and suggest what source to add to `raw/`. Do not fill the gap
   from general knowledge unless the user asks; if they do, label it
   `[general knowledge]`.
4. Ask whether to save the answer. If yes: write
   `wiki/answers/<question-in-kebab-case>.md` with `type: answer`, link
   it to every page it used, and add it to `wiki/index.md`.

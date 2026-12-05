---
name: ingest
description: Ingest new sources from raw/ into the wiki. Use when the user adds files to raw/ or says "ingest", "file this", or "process new sources".
---

# Ingest

1. Find sources not yet ingested: files in `raw/` (skip names starting
   with `_`) with no matching summary in `wiki/sources/`. If the user
   named a file, do only that one.
2. If a source looks like confidential client, employer or customer
   data, stop and ask. Never edit anything in `raw/`.
3. For each source:
   - Write `wiki/sources/<raw-file-name>.md`: a one-page summary with
     the source URL, key points, and the concepts it touches.
   - For every concept, process, table, class or data entity it touches,
     create or update its page in `wiki/` following the Wiki rules in
     CLAUDE.md. Add new facts; don't erase existing ones. If the new
     source contradicts a page, keep both claims and add a
     `> [!warning] Contradiction` callout citing each source.
   - Link everything with `[[double brackets]]`, both directions.
4. Update `wiki/index.md` with every new page.
5. Reply with a list: pages created, pages changed, open questions.

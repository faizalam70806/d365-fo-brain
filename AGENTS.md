# D365 F&O Brain · agent guide

Start with [progress](PROGRESS.md), [the index](wiki/index.md) and only
the pages needed for the task. Preserve [CLAUDE.md](CLAUDE.md), its
author profile, settings and saved workflows. These instructions describe
manual equivalents. They install no automation.

## Boundaries

- Treat `raw/` as strictly read-only. Never add, edit, move or delete its
  contents. Skip underscore-prefixed instructions. Stop on suspected
  confidential data. Use public Microsoft sources and synthetic Contoso
  or USMF examples. Keep unrelated files and history intact.
- Respect the repository's command restrictions, including no `rm` or
  `git push`. Work on a feature branch. No merging or external publication
  without explicit authorization.
- Wiki facts require eligible raw evidence or a checked Microsoft Learn
  article in `sources`. Mark unsupported material `[general knowledge]`
  or `[unverified]`. Never guess identifiers or menu paths. Label untested
  snippets, distinguish placeholders and record version limitations.
- Keep public project observations in `cases/` with commit-pinned evidence.
  Do not write to the vendor repository. Offline checks, native compilation
  and observed runtime outcomes are separate evidence.
- Write `output/` from wiki pages only. Cite them with wikilinks. Keep drafts private.

## Page contract

One idea per kebab-case Markdown file. Copy front matter from a similar
page. Use a scalar type and module, a single-line sources array (double
quote URLs with query strings) and an ISO updated date. The index keeps
its original minimal header. Define the topic, give a business example,
trace the mechanism, name failure checks, add interview and recall cues,
then related links. Add reciprocal topic links and an index entry.
Use the exact slug for every wikilink. Add a relative reading link for
GitHub in the index. Create a sourced stub before linking an absent topic.

## Eight reusable workflows

1. **Ingest** (`/ingest`). Compare eligible raw filenames with
   `wiki/sources/`. Summarize each new file under its basename, including
   URL when present, key points and linked topics. Cite the raw path on
   affected pages. Keep both sides of a contradiction with a warning and
   sources. Report created pages, edits and open questions.
2. **Ask** (`/ask`). Use only the wiki. Cite each point, state gaps and
   suggest evidence. Save to `wiki/answers/` only on request, with the
   underlying sources, backlinks and index entry.
3. **Expand**. Pick a small related cluster from the tracker. Open current
   Learn articles, check the exact claim and version, then update topics
   and the matching thematic Learn summary with article-to-page links.
   Never pretend an external article was a raw file.
4. **Audit**. Run `python3 tools/audit.py`. Read the affected sources to
   check semantics, stale versions and contradictions. After link changes
   run `python3 tools/audit.py --graph` then repeat the offline check.
5. **Weekly review** (`/weekly-review`). Keep wiki and raw read-only.
   List contradictions, orphans, missing topics, links, provenance flags
   and index omissions with suggested fixes in a dated output review.
   Report the five highest priorities. No scheduler is assumed.
6. **Interview**. Choose three linked questions from the bank, hide the
   answers and ask for mechanism, failure and evidence. Score against the wiki.
7. **Revise**. Use the workbook. Record misses, corrected explanations
   and next review dates. Mark unanswered points for sourcing.
8. **Practice**. Choose one lab, predict the result, identify a safe fixture,
   and compare with observed evidence. Keep unexecuted steps pending.
   Have the owner provide sanitized notes for future ingestion.

The original `/draft-post` workflow still produces drafts only. Finish
edits with validation results, outstanding evidence and tracker updates.

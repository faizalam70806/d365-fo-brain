---
type: concept
module: Platform / X++
sources: [https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-ref/xpp-data/xpp-data-perf, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-ref/xpp-data/xpp-update, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-ref/xpp-data/xpp-select-statement]
updated: 2026-12-19
---

# X++ performance

**One line:** Reduce unnecessary database work while preserving the business behavior of each operation.

## Count reads before tuning

A customer export fetches a group name inside a loop over 1,000 customers.
That code can issue one lookup per customer in addition to the initial
read. Cache behavior affects actual database calls. Start with the
joined read in [[select-and-joins]]. If a group can be missing, decide
whether an outer join is required to keep the customer.

## Compare two plans

| Measure | Baseline | Candidate |
| --- | --- | --- |
| Requested fields | Full buffers | Only keys and displayed values |
| Group lookup | Inside loop | Join in parent selection |
| Correctness | Save keys and missing groups | Compare keys, counts and missing groups |
| Cost | Record elapsed time and calls | Repeat with identical data and filters |

For writes, `update_recordset` describes a change to a set of records.
The platform can fall back to per-record work, for example with an
overridden update method or database logging. Inspect the operation's
specific fallback rules. A shorter statement alone proves no speedup.

## Common mistake and debugging

Skipping business methods or logging to make a benchmark faster can change the result. Inspect overrides, logging and affected rows before drawing conclusions.

## Interview and active recall

- **Interview:** Why might a faster query be incorrect? An inner join might drop customers with no matching group.
- **Recall:** How many lookup attempts does the original loop make for ten rows?

## Microsoft Learn

- [Conversion of operations from set-based to record-by-record](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-ref/xpp-data/xpp-data-perf)
- [Update data](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-ref/xpp-data/xpp-update)
- [Select statement](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-ref/xpp-data/xpp-select-statement)

## Related

- [[select-and-joins]]
- [[debugging-xpp]]
- [[learn-language]]
- [[rdp-and-temporary-tables]]

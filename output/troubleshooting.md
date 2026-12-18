# Common errors and troubleshooting

Start with a reproducible example. Preserve the earliest failure, company,
role and target version. These are symptoms, with no invented error codes.

| Symptom | First discriminating check | Action and verification |
| --- | --- | --- |
| Field unexpectedly blank | Is it projected? | Include it and compare a known row. [[record-buffers]] |
| Update rejected | Compare selection and write transaction levels | Select for update inside the same scope. Retest a missing record. [[transactions-and-exceptions]] |
| Extension never runs | Inspect hookability, signature and target | Use the exact stub and reproduce through the intended caller. [[event-handlers]] |
| Field visible only in designer | Check package and first sync failure | Compile fully, sync target and read the field. [[database-synchronization]] |
| Entity absent in DMF | Check label uniqueness and configuration keys | Resolve duplicates and finish refresh. [[data-entities]] |
| Collection missing | Inspect deployed metadata | Compare public collection name and API exposure. [[odata-and-data-management]] |
| Task ran only once | Check batch switch and recurrence | Inspect history and next occurrence. [[batch-processing]] |
| Report missing a line | Compare provider count with rendered count | Correct filter or grouping, then retest two vendors. [[ssrs-reports]] |
| List visible, row missing | Compare user, company and policy | Retest permitted and restricted records. [[security-roles-duties-privileges]] |
| Correct department rejected | Trace ledger assignment and branch | Verify allowed values and overrides. [[account-structures]] |
| Invoice remains open | Compare unapplied payments and settlement | Inspect actual allocations. [[accounts-receivable]] |

## Wiki sources

[[debugging-xpp]] · [[build-and-deployment]] · [[data-entities]]

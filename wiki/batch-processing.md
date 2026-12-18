---
type: concept
module: Platform / Frameworks
sources: [https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/sysadmin/batch-processing-overview, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/sysadmin/retryable-batch, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-ref/xpp-data/xpp-transaction]
updated: 2026-12-19
---

# Batch processing

**One line:** Batch processing runs work as jobs containing one or more tasks, with optional dependencies and recurrence.

## Schedule a daily exception digest

Contoso wants one summary after all company scans succeed.
A job is the unit to monitor. A task is one piece of executable work.
Allow independent scans to run together and make the summary depend
on their success.

```mermaid
flowchart LR
  A[Scan company A] -->|Success| C[Summary after both succeed]
  B[Scan company B] -->|Success| C
```

For dialogs with **Run in the background**, confirm **Batch processing**
is enabled. A recurrence alone can be ignored when the operation runs
immediately. Check job history, task messages and the next occurrence.

## Design for a second attempt

Suppose one task commits 40 rows then fails on row 41. A second attempt
must recognize rows already handled. **Idempotent** means repeating an
operation leaves the same intended result. Track the business key and
test repeated execution. Review configured task retries separately from
platform handling for transient SQL connection failures. Marking a task
retryable cannot make duplicate effects safe.

## Common mistake and debugging

A job marked failed can still have committed work. Inspect the failed task, its dependencies and recorded keys before restarting. Do not blindly resend a summary.

## Interview and active recall

- **Interview:** When can parallel work be unsafe? Two tasks may own the same row or depend on each other's output.
- **Recall:** Which switch and which evidence distinguish recurrence from a single run?

## Microsoft Learn

- [Batch processing overview](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/sysadmin/batch-processing-overview)
- [Enable batch retries](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/sysadmin/retryable-batch)
- [X++ transactional integrity](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-ref/xpp-data/xpp-transaction)

## Related

- [[sysoperation-framework]]
- [[transactions-and-exceptions]]
- [[workflow-framework]]
- [[learn-runtime]]

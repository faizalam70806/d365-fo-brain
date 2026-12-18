---
type: concept
module: Platform / Frameworks
sources: [https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/process-automation/run-process, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/sysadmin/retryable-batch, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/sysadmin/batch-processing-overview]
updated: 2026-12-19
---

# SysOperation framework

**One line:** SysOperation controllers coordinate operations that can be submitted as batch tasks.

## Separate finding work from doing work

Contoso wants to scan exceptions each morning. A controller coordinates
execution. Put the expensive evaluation in the operation itself. A
schedule answers *when*, while the business rule answers *which lines*.
Treat these as separate test cases.

## Read a documented integration

Microsoft's **process automation** framework is one consumer of
SysOperation. In that framework the polling method
`getListOfWorkToBePerformed` checks for work and returns batch-enabled
controllers derived from `SysOperationServiceController`. An empty list
means there is nothing to schedule. This callback belongs to process
automation. A standalone controller does not need to implement polling.

```mermaid
flowchart TD
  P[Process automation poll] --> D{Work available}
  D -->|No| N[Return empty list]
  D -->|Yes| C[Return controllers]
  C --> B[Framework creates batch tasks]
  B --> W[Execute business work]
```

## Design exercise

Trace a manual run and a scheduled run separately. Capture the controller,
operation, company, input values and task history where applicable.
For a parameterized design document the input boundary in [[data-contracts]].
Test the same candidate twice before enabling retries.

## Common mistake and debugging

Doing the full scan while polling stalls work discovery. Time discovery separately and look for an actual batch task before diagnosing a worker failure.

## Interview and active recall

- **Interview:** Why can a controller exist with no scheduled task? It may be invoked interactively, or discovery may return no work.
- **Recall:** Which component owns the polling callback in this example?

## Microsoft Learn

- [Run processes](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/process-automation/run-process)
- [Enable batch retries](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/sysadmin/retryable-batch)
- [Batch processing overview](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/sysadmin/batch-processing-overview)

## Related

- [[batch-processing]]
- [[data-contracts]]
- [[xpp-fundamentals]]
- [[learn-runtime]]

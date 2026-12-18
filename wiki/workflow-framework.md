---
type: concept
module: Platform / Frameworks
sources: [https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/workflow-system-architecture, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/sysadmin/batch-processing-overview]
updated: 2026-12-19
---

# Workflow framework

**One line:** Workflow coordinates a document through a configured process such as approval, with durable state between steps.

## Why approval can wait overnight

An expense report submitted today may be reviewed tomorrow. The
Application Object Server (AOS) hosts the X++ workflow runtime and
the managed runtime. A workflow **instance** represents one submission.
The runtime can save an idle instance and restore it for a later message.

```mermaid
sequenceDiagram
    participant U as Submitter
    participant X as X++ runtime
    participant Q as Message queue
    participant B as Messaging batch job
    participant M as Managed runtime
    U->>X: Submit expense report
    X->>Q: Enqueue activation
    B->>Q: Read message
    B->>M: Request activation
    M->>X: Report start through callback
    M->>M: Persist idle instance
```

## Find the boundary

For two similar submissions, keep separate document and instance
identifiers. Trace submission, queued activation, processing and current
approval state in order. Distinguish a missing activation from an active
instance awaiting a decision. A daily overdue list by itself provides no
evidence of an approval instance.

## Common mistake and debugging

Submitting again before locating the first instance obscures the failure. Check messaging job history and instance status before changing an approver.

## Interview and active recall

- **Interview:** Why is the user's click insufficient evidence of approval? Activation crosses a queue and a later decision can still be pending.
- **Recall:** Which runtime persists the idle instance?

## Microsoft Learn

- [Workflow system architecture](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/workflow-system-architecture)
- [Batch processing overview](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/sysadmin/batch-processing-overview)

## Related

- [[batch-processing]]
- [[procure-to-pay]]
- [[learn-runtime]]

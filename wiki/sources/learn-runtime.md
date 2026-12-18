---
type: source-summary
module: Development and execution
sources: ["https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/analytics/prevent-long-running-reports-timing-out", "https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-ref/xpp-classes-methods", "https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-ref/xpp-data/xpp-transaction", "https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-tools/build-operations", "https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-tools/hosted-build-automation", "https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-tools/models", "https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/extensibility/add-relation", "https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/architecture-overview", "https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/workflow-system-architecture", "https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/perf-test/testing-validation", "https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/process-automation/run-process", "https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/sysadmin/batch-processing-overview", "https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/sysadmin/retryable-batch", "https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/sysadmin/security-architecture", "https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/fin-ops/organization-administration/number-sequence-overview", "https://learn.microsoft.com/en-us/power-platform/developer/unified-experience/finance-operations-debug", "https://learn.microsoft.com/en-us/power-platform/developer/unified-experience/finance-operations-dev-overview"]
updated: 2026-12-19
---

# Microsoft Learn · Development and execution

**One line:** Use the unified tutorial for the cloud development loop.

## Reading notes

The build
article explains compilation order and the hosted agent article limits
the evidence available in CI. Compare actual SysTest execution with a
package build. The batch and workflow articles describe different
lifetimes for a task and an approval. Process automation documents one
SysOperation consumer, without promising a universal controller template.

## Article to topic map

- [Help prevent long-running reports from timing out](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/analytics/prevent-long-running-reports-timing-out) → [[architecture-and-development]]
- [Classes and methods](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-ref/xpp-classes-methods) → [[systest-framework]]
- [X++ transactional integrity](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-ref/xpp-data/xpp-transaction) → [[batch-processing]]
- [Build operations](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-tools/build-operations) → [[database-synchronization]], [[build-and-deployment]]
- [Build automation that uses Microsoft-hosted agents and Azure Pipelines](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-tools/hosted-build-automation) → [[database-synchronization]], [[build-and-deployment]], [[systest-framework]]
- [Models and packages](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-tools/models) → [[build-and-deployment]]
- [Add relations to tables through extension](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/extensibility/add-relation) → [[database-synchronization]]
- [Finance and operations application architecture](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/architecture-overview) → [[architecture-and-development]], [[build-and-deployment]]
- [Workflow system architecture](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/workflow-system-architecture) → [[architecture-and-development]], [[workflow-framework]]
- [Testing and validations](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/perf-test/testing-validation) → [[systest-framework]]
- [Run processes](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/process-automation/run-process) → [[sysoperation-framework]]
- [Batch processing overview](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/sysadmin/batch-processing-overview) → [[sysoperation-framework]], [[batch-processing]], [[workflow-framework]]
- [Enable batch retries](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/sysadmin/retryable-batch) → [[sysoperation-framework]], [[batch-processing]]
- [Security architecture](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/sysadmin/security-architecture) → [[architecture-and-development]]
- [Number sequences overview](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/fin-ops/organization-administration/number-sequence-overview) → [[architecture-and-development]]
- [Tutorial: Write, deploy, and debug X++ code](https://learn.microsoft.com/en-us/power-platform/developer/unified-experience/finance-operations-debug) → [[architecture-and-development]], [[database-synchronization]], [[build-and-deployment]]
- [Unified developer experience for finance and operations apps](https://learn.microsoft.com/en-us/power-platform/developer/unified-experience/finance-operations-dev-overview) → [[architecture-and-development]]

## Related

[[architecture-and-development]], [[database-synchronization]], [[build-and-deployment]], [[systest-framework]], [[sysoperation-framework]], [[batch-processing]], [[workflow-framework]]

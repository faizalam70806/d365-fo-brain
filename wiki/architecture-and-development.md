---
type: concept
module: Platform
sources: [https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/fin-ops/organization-administration/number-sequence-overview, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/architecture-overview, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/sysadmin/security-architecture, https://learn.microsoft.com/en-us/power-platform/developer/unified-experience/finance-operations-dev-overview, https://learn.microsoft.com/en-us/power-platform/developer/unified-experience/finance-operations-debug, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/workflow-system-architecture, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/analytics/prevent-long-running-reports-timing-out]
updated: 2026-12-19
---

# Architecture and development environments

**One line:** A cloud finance and operations environment runs the application and data behind authenticated entry points.

## Locate the code that actually ran

A developer changes a report but a buyer still sees the old behavior.
First distinguish the local Visual Studio workspace, the connected cloud
development environment and the environment the buyer opened.
An Entra tenant represents an organization. An environment hosts an
application instance. A company is business context within the application.

```mermaid
flowchart LR
  V[Visual Studio with extension] -->|Deploy selected model| D[Cloud development runtime]
  U[Provisioned user] --> A[Authorized entry point]
  A --> D
  D --> Q[(Application data)]
  D --> W[Workflow runtimes on AOS]
  R[Reporting Services] -->|Retrieve dataset| D
```

This is a logical dependency diagram. AOS means Application Object
Server. It hosts application services including workflow. Azure SQL
Database is among the cloud services used by the application.

## Unified development loop

Connect the Visual Studio tools to the intended developer environment.
Build the model, deploy the change, account for schema changes and
execute the deployed code. Record the target before debugging.
Microsoft documents changes to Lifecycle Services project creation.
Check the administration model for the tenant before following older
provisioning instructions.

## Common mistake and debugging

A local edit cannot change another environment's code. Compare the connected target, deployed model, role and company before changing the implementation.

## Interview and active recall

- **Interview:** Why can two users see different data in the same environment? Company context and security policies matter.
- **Recall:** Which component must receive a locally built change before you debug it in the cloud?

## Microsoft Learn

- [Finance and operations application architecture](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/architecture-overview)
- [Security architecture](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/sysadmin/security-architecture)
- [Unified developer experience for finance and operations apps](https://learn.microsoft.com/en-us/power-platform/developer/unified-experience/finance-operations-dev-overview)
- [Tutorial: Write, deploy, and debug X++ code](https://learn.microsoft.com/en-us/power-platform/developer/unified-experience/finance-operations-debug)
- [Workflow system architecture](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/workflow-system-architecture)
- [Help prevent long-running reports from timing out](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/analytics/prevent-long-running-reports-timing-out)

## Related

- [[models-and-packages]]
- [[security-roles-duties-privileges]]
- [[build-and-deployment]]
- [[learn-runtime]]

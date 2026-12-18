---
type: howto
module: Platform
sources: [https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-tools/hosted-build-automation, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-tools/build-operations, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-tools/models, https://learn.microsoft.com/en-us/power-platform/developer/unified-experience/finance-operations-debug, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/architecture-overview]
updated: 2026-12-19
---

# Build, deployment and application lifecycle management

**One line:** Application lifecycle management (ALM) tracks a change from source through build, testing, release and support.

## Promote a traceable change

Contoso adds a purchase screen control. A reviewer needs to know which
source produced the package, where it ran and who could use it.
Keep a release record for the exact revision tested.

| Stage | Evidence to retain |
| --- | --- |
| Source and review | Revision, model, package references, acceptance cases |
| Build | Compiler results, warnings reviewed, artifact identifier |
| Target deployment | Environment and versions, deployed artifact, sync outcome if needed |
| Runtime | SysTest results, intended role and denied role, business walkthrough |
| Release decision | Approved evidence, known risks, recovery plan and owner |

## What the pipeline proves

Microsoft-hosted build agents can compile X++ and produce deployable
packages. That workflow does not execute SysTest or database sync.
Move those checks to an appropriate runtime. A developer deployment
to a connected cloud environment is a separate step from a production
release. Use the supported route for the target administration model.

Source → package → sandbox → evidence review → authorized promotion.
Retest the delivered revision whenever a dependency changes.

## Common mistake and debugging

A green pipeline may represent compilation alone. Inspect the executed steps and match the tested artifact to the intended release before signing off.

## Interview and active recall

- **Interview:** Why preserve an artifact ID alongside a commit? It identifies what actually reached the target.
- **Recall:** Name two checks that need more than a hosted compilation agent.

## Microsoft Learn

- [Build automation that uses Microsoft-hosted agents and Azure Pipelines](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-tools/hosted-build-automation)
- [Build operations](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-tools/build-operations)
- [Models and packages](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-tools/models)
- [Tutorial: Write, deploy, and debug X++ code](https://learn.microsoft.com/en-us/power-platform/developer/unified-experience/finance-operations-debug)
- [Finance and operations application architecture](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/organization-administration/architecture-overview)

## Related

- [[database-synchronization]]
- [[systest-framework]]
- [[architecture-and-development]]
- [[learn-runtime]]

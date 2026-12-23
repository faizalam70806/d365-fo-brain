---
type: howto
module: Platform
sources: [https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-tools/build-operations, https://learn.microsoft.com/en-us/power-platform/developer/unified-experience/finance-operations-debug, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-tools/hosted-build-automation, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/extensibility/add-relation]
updated: 2026-12-19
---

# Database synchronization

**One line:** Database synchronization brings the database schema into line with compiled table and view metadata.

## A field exists in the designer but fails at runtime

Contoso adds a warehouse field through a table extension. Visual Studio
can display metadata before the target database reflects it. Keep the
build log and synchronization log as separate evidence.

1. Identify the changed table, field and owning package. Check the
   connected environment and referenced packages.
2. Fully compile the required assemblies first. Microsoft warns that a
   premature synchronization can misleadingly report success.
3. In unified development use the relevant deployment synchronization
   option. For the project-based Visual Studio workflow check the
   synchronization-on-build property or the explicit synchronization action.
4. Inspect the first failure and verify the new field through a test
   read and a controlled write in a disposable environment.

## Separate the operations

Metadata change → compile → deploy and synchronize the target → verify.
A data import moves business records. It cannot create the missing
application column. A hosted compilation pipeline alone has no runtime
for this synchronization.

## Common mistake and debugging

Repeated full synchronizations can obscure a missing dependency. Start at the first compiler or schema error and confirm the correct environment before retrying.

## Interview and active recall

- **Interview:** What evidence closes the issue? A successful sync after compilation plus a targeted field test.
- **Recall:** Which operation would you investigate after a successful build and a missing column?

## Microsoft Learn

- [Build operations](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-tools/build-operations)
- [Tutorial: Write, deploy, and debug X++ code](https://learn.microsoft.com/en-us/power-platform/developer/unified-experience/finance-operations-debug)
- [Build automation that uses Microsoft-hosted agents and Azure Pipelines](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-tools/hosted-build-automation)
- [Add relations to tables through extension](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/extensibility/add-relation)

## Related

- [[build-and-deployment]]
- [[tables-and-table-relations]]
- [[learn-runtime]]
- [[models-and-packages]]

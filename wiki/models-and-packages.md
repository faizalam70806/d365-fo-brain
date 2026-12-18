---
type: concept
module: Platform
sources: [https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/extensibility/customization-overlayering-extensions, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-tools/models, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/extensibility/extensibility-home-page, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-tools/build-operations]
updated: 2026-12-19
---

# Models and packages

**One line:** a model organizes elements at design time. Its package groups one or more models for compilation and deployment.

## From an element to a release

Follow a Contoso warehouse field from its table extension into its model.
The model belongs to one package, which contains metadata, binaries and
resources. A **deployable package** can carry several packages to a runtime.

```mermaid
flowchart LR
  E[Table extension] --> M[Custom model]
  M --> P[Custom package]
  P -. references .-> S[Standard package]
  P --> A[Deployable package]
  A --> T[Test environment]
```

## Why layers still appear

A layer sets precedence when versions of the same object exist.
In the legacy overlayering model a higher layer changed an object within
the same package. Microsoft's wizard example uses USR for user
customizations. A layer does not supply missing references. Current
customizations use extensions in a new package. See [[extensions-vs-overlayering]].

## Diagnose a missing type

Locate the element and its owning model in Application Explorer.
Inspect the model dependencies, check the referenced package is available,
then rebuild with the required dependencies. If a table changed, follow
[[database-synchronization]]. Moving code into a standard package to
make a symbol visible defeats isolation.

**Interview:** Why can two models ship together? The deployment boundary
can include multiple models. **Recall:** draw the difference between
a reference and containment in the diagram.

## Related

- [[extensions-vs-overlayering]]
- [[chain-of-command]]
- [[architecture-and-development]]
- [[learn-extension]]
- [[tables-and-table-relations]]

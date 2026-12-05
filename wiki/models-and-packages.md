---
type: concept
module: Platform
sources: [https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/extensibility/customization-overlayering-extensions]
updated: 2026-12-05
---

# Models and packages

**One line:** a **model** is a group of elements (tables, classes, forms)
you develop together; a **package** is the deployable unit that compiles
one or more models into an assembly.

## Verified

- Overlayering models must be in the **same package** as the model they
  override ([[extensions-vs-overlayering]]).
- Extension models go in **their own package**: *Create model* wizard →
  **Create new package** (step 2). They compile to isolated assemblies.

## Stub: to expand

Add a source on models, packages and layers (e.g. the Microsoft Learn
"Models and packages" page) to `raw/` and run `/ingest`.

## Related

- [[extensions-vs-overlayering]]
- [[chain-of-command]]

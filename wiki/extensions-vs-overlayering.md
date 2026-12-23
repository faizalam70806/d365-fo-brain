---
type: concept
module: Platform / X++ extensibility
sources: [https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/extensibility/customization-overlayering-extensions, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/extensibility/extensibility-home-page]
updated: 2026-12-23
---

# Extensions vs overlayering

**One line:** Extensions add functionality from a separate package. Legacy
overlayering replaced standard elements in a higher layer.

## Add one field without touching the standard table

Contoso needs a delivery rating on a standard table. An extension holds
that field in Contoso's own package. The standard table stays as
Microsoft shipped it, so an update can replace it without a code merge.

## Overlayering

- You create a model in a **higher layer** (e.g. SLN, ISV, VAR) that
  overrides code and metadata from lower layers.
- The overlaying model must sit in the **same package** as the model it
  changes.
- Microsoft notes this can make upgrades more expensive, because your
  changes are tangled with theirs. Microsoft now supports extensions as the
  customization framework. Overlayering is historical context only.

## Extensions

- Live in **their own package**: create one with the *Create model*
  wizard and choose **Create new package** on step 2.
- Compile to **isolated assemblies**, which helps ALM, design-time
  performance, servicing and upgrades.
- Can: add new elements, extend existing ones, add class extensions
  ([[chain-of-command]]), [[event-handlers]] and plug-ins.
- In Visual Studio: right-click an element in Application Explorer →
  **Create extension**.

### What you can extend

Tables, views and [[data-entities]], enums (only if `IsExtensible = True`),
EDTs, queries, menus, security roles and duties (see
[[security-roles-duties-privileges]]), labels (file named
`<Label>_Extension`), and forms (controls and data sources).

> [!warning] Extensible enums
> Don't write X++ that depends on an extensible enum's **integer values**:
> that's unsupported, because extensions from different models can add
> values.

### Framework events

Framework events can have **multiple subscribers**. Handlers run
in **no guaranteed order**, inside the same transaction as the base method.

## Common mistake and debugging

Creating the extension in the wrong model leaves the change outside your
release. Confirm the owning model and package first. If a change has no
effect, check that the package was built and that the element allows the
extension, such as `IsExtensible` on an enum.

## Interview and active recall

- **Interview:** Why do extensions make updates easier? They compile into a separate assembly, so standard code is not modified.
- **Recall:** Which package holds an overlayered change, and which holds an extension?

## Related

- [[chain-of-command]]
- [[event-handlers]]
- [[models-and-packages]]
- [[learn-extension]]

---
type: concept
module: Platform / X++ extensibility
sources: [https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/extensibility/customization-overlayering-extensions]
updated: 2026-12-05
---

# Extensions vs overlayering

**One line:** two ways to customize D365 F&O. Overlayering *replaces*
standard code in a higher layer; extensions *add to* it from a separate
package. Extensions are the way to go.

## Overlayering

- You create a model in a **higher layer** (e.g. SLN, ISV, VAR) that
  overrides code and metadata from lower layers.
- The overlaying model must sit in the **same package** as the model it
  changes.
- Microsoft notes this can make upgrades more expensive, because your
  changes are tangled with theirs. [general knowledge: Microsoft's own
  application models are now locked against overlayering.]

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

Standard events are **multicast delegates**: every subscriber is called,
in **no guaranteed order**, inside the same transaction as the base method.

## Related

- [[chain-of-command]]
- [[event-handlers]]
- [[models-and-packages]]

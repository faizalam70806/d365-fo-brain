---
type: concept
module: Platform / X++
sources: [https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-ref/xpp-data-edt, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-ref/xpp-data-primitive, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/financial/dimension-fk-edt-usage, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/extensibility/customization-overlayering-extensions, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/extensibility/customize-model-elements-extensions]
updated: 2026-12-19
---

# Extended data types and enums

**One line:** An extended data type (EDT) gives a value business meaning. An enum names a set of choices.

## Decide what a field represents

Consider a warehouse reference and a validation event. A reference
identifies a particular warehouse. A named event selects one stage of
processing. Giving both a plain integer loses the distinction.

| Question | Choice | Example |
| --- | --- | --- |
| Does this value have a reusable business definition? | EDT based on a type | `DimensionDefault` for a set of defaults |
| Is this one of several named alternatives? | Enum element | `DataEventType::ValidatedWrite` |
| Must a value match a related record? | Inspect the table relation as well | Warehouse key |

## Trace the meaning

Field → EDT → underlying type and properties → relation where applicable.
An EDT can inherit from another EDT. Inspect its ancestry before changing a shared definition.

Untested X++ declaration exercise using documented symbols.

```xpp
DimensionDefault defaults;
DataEventType stage = DataEventType::ValidatedWrite;
```

The first declaration alone retrieves no record. The second selects an
event value. It registers no handler. See [[event-handlers]].

## Common mistake and debugging

Code comparing an extensible enum to a stored ordinal can break when models change. Inspect the symbolic element, the enum's extensibility and every numeric comparison.

## Interview and active recall

- **Interview:** Why does an ID's type matter to finance? The dimension framework uses EDTs to identify references.
- **Recall:** Which declaration describes a choice? Which needs a lookup to display its values?

## Microsoft Learn

- [X++ extended data types](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-ref/xpp-data-edt)
- [X++ Primitive data types](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-ref/xpp-data-primitive)
- [Choosing the correct extended data type (EDT) for financial dimension foreign keys](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/financial/dimension-fk-edt-usage)
- [Customize through extension and overlayering](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/extensibility/customization-overlayering-extensions)
- [Customize model elements through extension](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/extensibility/customize-model-elements-extensions)

## Related

- [[tables-and-table-relations]]
- [[financial-dimensions]]
- [[learn-language]]
- [[xpp-fundamentals]]

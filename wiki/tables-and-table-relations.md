---
type: table
module: Platform / X++
sources: [https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/extensibility/add-relation, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-ref/xpp-data/xpp-select-statement, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-ref/xpp-data-edt]
updated: 2026-12-19
---

# Tables, fields and relations

**One line:** A table describes records, fields hold values and a relation describes how records correspond.

## Design a warehouse lookup

Contoso needs an extra warehouse reference on an item. Microsoft's
extension example introduces `MyInventLocationId` on an extension of
`InventTable`. That name belongs to the example. The target is
`InventLocation.InventLocationId`.

1. Identify the business key and choose a compatible field type.
2. In the table extension define the related table and the field mapping.
3. Check relationship type and **cardinality**, the number of related
   records permitted on each side. Many items might reference one warehouse.
4. Build, synchronize and test a valid key, a missing key and a blank
   value against the intended requirement.

## Read a relation as a question

For a different example, this untested X++ fragment asks for customers
whose group exists. An explicit join expresses a read condition. Relation
metadata also supports validation and lookups.

```xpp
CustTable c;
CustGroup g;
while select AccountNum from c
    exists join g where g.CustGroup == c.CustGroup
{
    info(c.AccountNum);
}
```

## Common mistake and debugging

A matching label on two fields proves little. Inspect the target key and both mapped fields, then reproduce the lookup in a known company. Check whether the proposed relation permits blank references.

## Interview and active recall

- **Interview:** Why test a missing key? A successful lookup alone never exercises validation.
- **Recall:** Draw the arrow from the example's added field to its target.

## Microsoft Learn

- [Add relations to tables through extension](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/extensibility/add-relation)
- [Select statement](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-ref/xpp-data/xpp-select-statement)
- [X++ extended data types](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-ref/xpp-data-edt)

## Related

- [[record-buffers]]
- [[models-and-packages]]
- [[database-synchronization]]
- [[edts-and-enums]]
- [[learn-language]]

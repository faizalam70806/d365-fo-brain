---
type: concept
module: Platform / X++
sources: [https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-ref/xpp-data-composite, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-ref/xpp-data/xpp-select-statement, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-ref/xpp-data/xpp-update]
updated: 2026-12-19
---

# Record buffers

**One line:** A table variable holds the current field values that X++ reads or prepares to write.

## Read only what you need

A support engineer needs to know whether demo account 4000 exists.
A buffer is a variable in the program. Reading fills it, assigning a
field changes the variable, and persistence requires a database operation.

Untested X++ read in a demo company. The account need not exist.

```xpp
CustTable c;
select firstOnly RecId, AccountNum from c
    where c.AccountNum == '4000';
if (c.RecId)
{
    info(c.AccountNum);
}
```

## Predict the debugger

| Condition | What to expect |
| --- | --- |
| Match | Selected record identifier (`RecId`) is nonzero |
| No match | Zero identifier, branch skipped |
| Match but `CustGroup` omitted | Field contains its default value in this projection |

A **projection** is the list of fields requested. For a list of customers
use `while select`. Process each row inside the loop as the same buffer
takes on new values.

## Common mistake and debugging

Removing `RecId` from this field list invalidates the existence check. Compare the projection with the fields the caller reads before concluding that stored data is missing.

## Interview and active recall

- **Interview:** Why can a blank group in Locals be misleading? The select might never have requested it.
- **Recall:** Which fields must remain for both the check and the message?

## Microsoft Learn

- [X++ composite data types](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-ref/xpp-data-composite)
- [Select statement](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-ref/xpp-data/xpp-select-statement)
- [Update data](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-ref/xpp-data/xpp-update)

## Related

- [[select-and-joins]]
- [[transactions-and-exceptions]]
- [[debugging-xpp]]
- [[learn-language]]
- [[tables-and-table-relations]]

---
type: concept
module: General ledger
sources: [https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/financial-dimensions, https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/configure-account-structures, https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/financial-dimension-sets, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/financial/dimension-fk-edt-usage]
updated: 2026-12-23
---

# Financial dimensions

**One line:** accounting attributes (department, cost
center, project…) that become **segments of the ledger account**, so you
can slice the P&L or trial balance by them.

## Two types

| | Custom dimension | Entity-backed dimension |
| :--- | :--- | :--- |
| Values come from | Typed in on **Financial dimension values** page | An existing record type, chosen with **Use values from** (e.g. Projects, Departments) |
| Where you add values | The Financial dimension values page | The source page (e.g. the Project page) |
| Sharing | **Always shared** across legal entities | Shared, or **company-striped** (per legal entity) |
| Limits | Value max **30 characters** | Usable once referenced in a transaction, posting profile or journal |

## Legal entity overrides

You can suspend or restrict a value **per legal entity**, with an owner
and an active date range. A shared-level override can't be stricter than
a legal-entity override.

## Things to know

- **Financial tags** are a lighter alternative: up to 20 user-defined tags
  that don't become account segments.
- Microsoft describes deprecation of the **Financial dimension service**
  in Finance 10.0.49. This is a journal import optimization. Financial
  dimensions themselves remain part of ledger accounting.

## Follow a department

A main account describes what was spent. Department can show who
incurred it. [[account-structures]] govern which combinations are valid.
A **dimension set** orders dimensions to summarize balances. Compare a
main-account trial balance with one grouped by main account and department.
Changing a reporting set cannot make an invalid journal line valid.

## Developer angle

Inspect the field's extended data type before interpreting an ID.
`DimensionDefault` points to `DimensionAttributeValueSet` for defaults.
`LedgerDimensionAccount` references `DimensionAttributeValueCombination`
for a ledger account. A dynamic account field can also represent a
vendor or customer depending on account type. Never infer the target
from a numeric value alone. See [[edts-and-enums]].

## Common mistake and debugging

A valid dimension value can still be the wrong one, and the voucher will
balance anyway. Compare the default on the master record, the value on
the document line and the posted combination. If a value is rejected, check
legal entity overrides, active dates and the account structure.

## Interview and active recall

- **Interview:** How does a dimension differ from a financial tag? A dimension becomes part of the ledger account. A tag does not.
- **Recall:** Which type of dimension takes its values from an existing record type?

## Related

- [[data-entities]]
- [[procure-to-pay]] (PO lines and vendor invoices carry dimensions)
- [[number-sequences]]
- [[general-ledger]]
- [[inventory-dimensions]]
- [[learn-ledger]]

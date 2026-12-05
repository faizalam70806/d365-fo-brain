---
type: concept
module: General ledger
sources: [https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/financial-dimensions]
updated: 2026-12-05
---

# Financial dimensions

**One line:** extra tags on every ledger posting (department, cost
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
- The **Financial dimension service** is deprecated from 11 September 2026
  (Finance 10.0.49).
- [general knowledge] Menu path: **General ledger → Chart of accounts →
  Dimensions → Financial dimensions**.
- [general knowledge] Which dimensions appear with which main accounts is
  controlled by **account structures**
  (General ledger → Chart of accounts → Structures). *Needs a source.*

## Developer angle

[general knowledge] In X++, a full ledger account plus dimensions is
stored as a `DimensionAttributeValueCombination` record and referenced
by a `LedgerDimension` RecId field. *Verify before relying on it.*

## Related

- [[data-entities]]
- [[procure-to-pay]] (PO lines and vendor invoices carry dimensions)
- [[number-sequences]]

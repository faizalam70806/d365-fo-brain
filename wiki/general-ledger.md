---
type: module
module: General ledger
sources: [https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/general-ledger, https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/configure-account-structures, https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/financial-dimension-sets, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/financial/dimension-fk-edt-usage]
updated: 2026-12-23
---

# General ledger

**One line:** The general ledger (GL) classifies a legal entity’s debit and credit entries using a chart of accounts.

## Read a balanced voucher

A voucher groups accounting entries for review. Imagine Contoso records
a 100 service expense on credit. This is a simplified teaching example
with no tax, currency difference or prescribed account numbers.

| Account purpose | Debit | Credit |
| --- | ---: | ---: |
| Service expense, Department 010 | 100 | 0 |
| Vendor liability | 0 | 100 |

Source document → accounting entries → ledger balances → trial balance.
The main account groups the type of entry. A dimension adds an analysis
axis. A **trial balance** groups account balances for review.

## Test the classification

Imagine the expense was coded to 020 instead. Total debits and credits
still agree. Compare the source's intended department with the posted
combination, then examine a dimension set that includes Department.
The main-account-only view hides this classification error.

## Common mistake and debugging

A balanced voucher can still carry a valid but incorrect dimension. Trace the posted combination and distinguish it from master record defaults.

## Interview and active recall

- **Interview:** Why review a dimensional trial balance? It reveals classification errors hidden by a total.
- **Recall:** Which side of this example increases the expense?

## Microsoft Learn

- [General ledger home page](https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/general-ledger)
- [Account structures overview](https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/configure-account-structures)
- [Financial dimension sets](https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/financial-dimension-sets)
- [Choosing the correct extended data type (EDT) for financial dimension foreign keys](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/financial/dimension-fk-edt-usage)

## Related

- [[record-to-report]]
- [[account-structures]]
- [[financial-dimensions]]
- [[posting-profiles]]
- [[period-close]]
- [[learn-ledger]]

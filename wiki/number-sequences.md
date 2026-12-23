---
type: concept
module: Organization administration
sources: [https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/fin-ops/organization-administration/number-sequence-overview, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/fin-ops/organization-administration/tasks/set-up-number-sequences-individual-basis]
updated: 2026-12-23
---

# Number sequences

**One line:** the engine that generates readable, unique IDs for records
and documents: customer accounts, purchase orders, vouchers.

## Two companies, the same number

Contoso has two companies, and both create purchase order `PO-0001`.
With a company scope that is expected, because each company counts
separately. With a shared scope it would be a problem worth tracing.

## Scope: who shares the sequence

| Scope | Meaning |
| :--- | :--- |
| Shared | One sequence and format for the whole organization |
| Company | One per company |
| Legal entity | One per legal entity |
| Operating unit | One per operating unit |

Company and Legal entity can be combined with **Fiscal calendar period**
(e.g. restart every year). Non-shared scopes can include a **scope
segment** such as the legal entity code.

## Format: segments

- **Constant:** fixed text such as `PO-`.
- **Alphanumeric:** `#` = incrementing digit, `&` = incrementing letter.
- Example: `#####_2017` → `00001_2017`.
- Example: segments `CS` + `-EXPENSE-` + `####` → `CS-EXPENSE-0039`.

## Continuous vs non-continuous

| | Continuous | Non-continuous |
| :--- | :--- | :--- |
| Gaps? | Designed to avoid gaps, cleanup may be needed | May skip numbers |
| Order? | Numbers may be used out of order | Used in order |
| Performance | Slower (needs cleanup after crashes) | Faster |
| Use when | A regulation demands no gaps | **Default choice** |

- Preallocation is set on the **Performance** FastTab.
- Continuous sequences got performance improvements in 10.0.36 (GA),
  preallocating 5 numbers by default.
- A **cleanup** process reclaims numbers lost to crashes. Run it as an
  off-peak batch job.

## Where to set them up

- Associate a reference with a sequence in its intended scope.
- Check the reference assignment and scope when the same number
  appears in two companies.
- Setup path: **Organization administration → Number
  sequences → Number sequences**.

## Common mistake and debugging

Choosing continuous numbering "to be safe" costs performance and may need
cleanup. If a number is missing, first ask whether the sequence is
non-continuous, where gaps are normal. For a duplicate, compare the scope
and company before looking at the format.

## Interview and active recall

- **Interview:** When is a continuous sequence justified? When a regulation does not allow gaps.
- **Recall:** What does `####` produce for the number 39?

## Related

- [[procure-to-pay]] (PO numbers, invoice vouchers)
- [[financial-dimensions]]
- [[learn-ledger]]

---
type: concept
module: General ledger
sources: [https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/configure-account-structures, https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/financial-dimension-sets, https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/financial-dimensions]
updated: 2026-12-19
---

# Account structures

**One line:** An account structure defines the order and allowed combinations of main account and financial dimension segments.

## Why a valid department can fail

Assume Contoso requires Department 010 or 020 on expense account
610000. Department 030 exists but falls outside this rule. Treat the
following as synthetic test data.

| Account | Department | Expected structural check |
| --- | --- | --- |
| 610000 | 010 | Allowed |
| 610000 | 030 | Outside the branch |
| 610000 | blank | Missing required segment |

Company ledger → assigned structure selected by main account → allowed
path through segments → additional applicable rules. The main account
is required, although it need not appear first. Overlapping main account
coverage on the same ledger makes selection ambiguous.

## Why several rows changed

The grid flattens a tree. Several displayed rows can share one parent
branch. Editing that parent affects each path below it. In a sandbox,
capture the allowed paths before a change, then retest sibling rows
and any conditional segments added by advanced rules.

## Common mistake and debugging

Changing a trial balance set cannot repair an entry rule. Check the ledger assignment, segment path and company-specific value restrictions before editing a shared branch.

## Interview and active recall

- **Interview:** Can a department exist but be invalid here? Yes, existence and combination validity are different checks.
- **Recall:** Draw a branch with two leaves. Which edit changes both?

## Microsoft Learn

- [Account structures overview](https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/configure-account-structures)
- [Financial dimension sets](https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/financial-dimension-sets)
- [Financial dimensions](https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/financial-dimensions)

## Related

- [[financial-dimensions]]
- [[general-ledger]]
- [[learn-ledger]]

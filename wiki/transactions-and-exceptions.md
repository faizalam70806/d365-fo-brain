---
type: concept
module: Platform / X++
sources: [https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-ref/xpp-data/xpp-select-statement, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-tools/debug-xpp, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-ref/xpp-data/xpp-transaction, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-ref/xpp-exceptions, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-ref/xpp-data/xpp-update]
updated: 2026-12-19
---

# Transactions and exception handling

**One line:** An X++ transaction groups writes so they commit together or roll back on failure.

## Protect one change

Imagine an approved adjustment to a demo customer's credit limit.
Keep selection and update at the same transaction level. The **forUpdate**
check asks whether this record was selected for update. The **ttsLevel**
check asks whether the write is in the same transaction scope.

Untested X++ write example for an isolated disposable fixture only.
Assume the caller has validated the change. This omits business approvals.

```xpp
CustTable c;
ttsBegin;
select firstOnly forUpdate c where c.AccountNum == '4000';
if (!c.RecId)
{
    throw error("Demo customer missing");
}
c.CreditMax = 5000;
c.update();
ttsCommit;
```

## Follow a failure

Begin → read → throw on missing record → transaction aborts.
On success the outermost commit makes the changes durable. An inner
commit cannot protect work from a later outer abort.

Catch ordinary failures outside the transaction. Explicitly typed
`UpdateConflict` and `DuplicateKeyException` handlers have special
rules inside transactions. If retrying a conflict, first re-read the
state and limit attempts. A retry must be safe after other work completed.

## Common mistake and debugging

Selecting before `ttsBegin` then writing inside it breaks the scope rule. Inspect the transaction level at both statements. Logging an error alone is different from throwing it.

## Interview and active recall

- **Interview:** Why can a nested commit still roll back? The enclosing transaction still controls durability.
- **Recall:** Sketch the missing-customer path. Does it reach the write?

## Microsoft Learn

- [X++ transactional integrity](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-ref/xpp-data/xpp-transaction)
- [X++ exception handling](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-ref/xpp-exceptions)
- [Update data](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-ref/xpp-data/xpp-update)

## Related

- [[record-buffers]]
- [[batch-processing]]
- [[debugging-xpp]]
- [[event-handlers]]
- [[learn-language]]

# X++ developer cheat sheet

## Start with the shape of the result

| Need | X++ choice | Check |
| --- | --- | --- |
| One matching record | `select firstOnly` | Sort if the chosen row matters |
| Every matching record | `while select` | Use current row inside the loop |
| Pairs of matching records | `join` | One parent may repeat |
| Parent with at least one match | `exists join` | No child fields |
| Parent without a match | `notexists join` | Verify the correlation key |
| Keep unmatched parents | `outer join` | Project the child identifier to detect a match |

## Read and predict

Untested X++ fragment for a demo company.

```xpp
CustTable c;
select firstOnly RecId, AccountNum from c
    where c.AccountNum == '4000';
if (c.RecId)
{
    info(c.AccountNum);
}
```

Expect one message on a match, none otherwise. A group field was never requested.

## Before writing

- Keep selection for update and the write at the same transaction level.
- Check the record before changing it. Throw on a missing required row.
- Handle ordinary failures outside the transaction. The outermost commit determines success.
- Inspect overrides and logging before predicting set-based performance.

## Before extending

Use a wrapper for state across `next`. Check hookability and signature.
Use the actual event stub for an independent reaction. Assume no handler
order. Debug with company, user, caller and transaction level visible.

## Wiki sources

[[xpp-fundamentals]] · [[record-buffers]] · [[select-and-joins]] · [[transactions-and-exceptions]] · [[event-handlers]] · [[chain-of-command]] · [[xpp-performance]] · [[debugging-xpp]]

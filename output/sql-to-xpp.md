# SQL to X++ comparison guide

Work on paper or in an isolated teaching database. SQL snippets assume
synthetic single-company rows. Application security and company context
must be considered separately. All snippets are untested.

## Translate the intention

| Intention | T-SQL | X++ |
| --- | --- | --- |
| Read a column | `SELECT AccountNum FROM Customers` | `while select AccountNum from c` plus a loop body |
| Pick a first row | `TOP (1)` with a deterministic order | `firstOnly` with the same ordering intent |
| Compare values | `=` | `==` in a predicate |
| Match rows | `JOIN … ON` | `join … where` |
| Require a match | `WHERE EXISTS` with a correlated subquery | `exists join` with a correlated condition |
| Missing right row | Left join with NULL on the right | Outer join with default right-side values |

## Translate a directory

```sql
SELECT c.AccountNum, g.Name
FROM Customers AS c
JOIN GroupsDemo AS g ON g.CustGroup = c.CustGroup;
```

```xpp
CustTable c;
CustGroup g;
while select AccountNum, CustGroup from c
    join Name from g
    where g.CustGroup == c.CustGroup
{
    info(strFmt("%1 %2", c.AccountNum, g.Name));
}
```

SQL returns a result set. The X++ loop visits each pair in buffers.
For a projected existence check include the identifier you will test.

## Predict before rewriting

Create paper groups A and B. Assign customers 1 and 2 to A. Start from
groups and predict inner, existence, anti and outer results.
Expect two pairs, A once, B once and three rows respectively.
Changing an inner join to existence removes child fields and repetition.
For writes, design around application methods and transaction checks
instead of translating a database update mechanically.

## Wiki sources

[[record-buffers]] · [[select-and-joins]] · [[queries]] · [[transactions-and-exceptions]] · [[xpp-performance]]

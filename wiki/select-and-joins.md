---
type: concept
module: Platform / X++
sources: [https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-ref/xpp-data/xpp-select-statement, "https://learn.microsoft.com/en-us/sql/t-sql/queries/select-transact-sql?view=sql-server-ver17", "https://learn.microsoft.com/en-us/sql/t-sql/queries/top-transact-sql?view=sql-server-ver17", "https://learn.microsoft.com/en-us/sql/relational-databases/performance/joins?view=sql-server-ver17"]
updated: 2026-12-19
---

# Select statements and joins

**One line:** A select reads records into buffers. A join decides which records from different sources belong together.

## Decide the grain first

**Grain** means what one output row represents. For a Contoso customer
directory return one customer with its group name. To list groups that
have customers, start from the group and ask whether any customer exists.

Untested X++ directory fragment.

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

Equivalent relationship on synthetic SQL practice tables, untested.
Assume one company. This exercise omits application security and company
filtering. Use an isolated teaching database.

```sql
SELECT c.AccountNum, g.Name
FROM Customers AS c
JOIN GroupsDemo AS g ON g.CustGroup = c.CustGroup;
```

## Predict row counts

One group has two customers, another has none. Start with groups.
An inner join gives two pairs. An `exists join` gives one qualifying
group without customer fields. A `notexists join` gives the empty group.
An `outer join` keeps the missing match too, yielding three rows with
default X++ values on the unmatched side.

For a single sorted result, pair `firstOnly` with `order by` and a
tie-breaker. The SQL analogue is `TOP (1)` with `ORDER BY`.

## Common mistake and debugging

A repeated group can be a correct pair repeated for different customers. Compare keys before deduplicating. Count parent rows first and add one join at a time.

## Interview and active recall

- **Interview:** Which join finds groups with no customer? Start with the group and apply an anti-join (`notexists join`).
- **Recall:** For three matches and one empty parent, predict all four counts.

## Microsoft Learn

- [Select statement](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-ref/xpp-data/xpp-select-statement)
- [SELECT (Transact-SQL)](https://learn.microsoft.com/en-us/sql/t-sql/queries/select-transact-sql?view=sql-server-ver17)
- [TOP (Transact-SQL)](https://learn.microsoft.com/en-us/sql/t-sql/queries/top-transact-sql?view=sql-server-ver17)
- [Joins (SQL Server)](https://learn.microsoft.com/en-us/sql/relational-databases/performance/joins?view=sql-server-ver17)

## Related

- [[queries]]
- [[xpp-performance]]
- [[record-buffers]]
- [[learn-language]]

---
type: concept
module: Platform / X++
sources: ["https://learn.microsoft.com/en-us/previous-versions/dotnet/api/dynamics.ax.application.query?view=dyn-finops-dotnet", "https://learn.microsoft.com/en-us/previous-versions/dotnet/api/dynamics.ax.application.queryrun?view=dyn-finops-dotnet", https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-ref/xpp-data/xpp-select-statement]
updated: 2026-12-19
---

# Queries and QueryRun

**One line:** A Query describes a selection. QueryRun executes it and moves through its results.

## A reusable customer list

A buyer may want a different filter each time. A query separates the
structure from iteration. A **data source** identifies a table. A
**range** restricts a field's allowed values. Inspect the source
(`QueryBuildDataSource`) before adding a range (`QueryBuildRange`).

Designer or caller defines sources → apply ranges and sorting →
construct a runner → advance → read the current buffer.

## Walk a prepared query

Untested X++ fragment. The caller must supply a `Query` parameter
`_query` with `CustTable` as its first source.

```xpp
QueryRun runner = new QueryRun(_query);
CustTable customer;
while (runner.next())
{
    customer = runner.getNo(1);
    info(customer.AccountNum);
}
```

Microsoft currently serves the two API entries below in its previous
versions collection. Verify signatures and source order on the target
build. Use a straightforward [[select-and-joins|select]] for a fixed
read when no caller needs to adjust the definition.

## Common mistake and debugging

A positional read is fragile when source order changes. Inspect the query tree and effective ranges, then compare the first key with a fixed select under the same company.

## Interview and active recall

- **Interview:** What advances the result? The runner's `next()` call.
- **Recall:** Where would you inspect a hidden filter before stepping through each row?

## Microsoft Learn

- [Query class (archived)](https://learn.microsoft.com/en-us/previous-versions/dotnet/api/dynamics.ax.application.query?view=dyn-finops-dotnet)
- [QueryRun class (archived)](https://learn.microsoft.com/en-us/previous-versions/dotnet/api/dynamics.ax.application.queryrun?view=dyn-finops-dotnet)
- [Select statement](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-ref/xpp-data/xpp-select-statement)

## Related

- [[select-and-joins]]
- [[forms-and-patterns]]
- [[learn-language]]

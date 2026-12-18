---
type: source-summary
module: X++ language and data
sources: ["https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-ref/xpp-classes-methods", "https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-ref/xpp-data-composite", "https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-ref/xpp-data-edt", "https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-ref/xpp-data-primitive", "https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-ref/xpp-data/xpp-data-perf", "https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-ref/xpp-data/xpp-select-statement", "https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-ref/xpp-data/xpp-transaction", "https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-ref/xpp-data/xpp-update", "https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-ref/xpp-exceptions", "https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-tools/debug-xpp", "https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/extensibility/add-relation", "https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/extensibility/customization-overlayering-extensions", "https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/extensibility/customize-model-elements-extensions", "https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/extensibility/method-wrapping-coc", "https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/financial/dimension-fk-edt-usage", "https://learn.microsoft.com/en-us/power-platform/developer/unified-experience/finance-operations-debug", "https://learn.microsoft.com/en-us/power-platform/developer/unified-experience/finance-operations-dev-overview", "https://learn.microsoft.com/en-us/previous-versions/dotnet/api/dynamics.ax.application.query?view=dyn-finops-dotnet", "https://learn.microsoft.com/en-us/previous-versions/dotnet/api/dynamics.ax.application.queryrun?view=dyn-finops-dotnet", "https://learn.microsoft.com/en-us/sql/relational-databases/performance/joins?view=sql-server-ver17", "https://learn.microsoft.com/en-us/sql/t-sql/queries/select-transact-sql?view=sql-server-ver17", "https://learn.microsoft.com/en-us/sql/t-sql/queries/top-transact-sql?view=sql-server-ver17"]
updated: 2026-12-19
---

# Microsoft Learn · X++ language and data

**One line:** Follow the examples from a typed field to a projected buffer.

## Reading notes

The select
reference covers existence joins and omitted fields. Compare the SQL
references only on isolated single-company fixtures. The two archived
API pages distinguish the query definition from the cursor. Confirm those
signatures in the target tools. The transaction and exception articles
explain why update selection and commit scope must be reviewed together.

## Article to topic map

- [Classes and methods](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-ref/xpp-classes-methods) → [[xpp-fundamentals]]
- [X++ composite data types](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-ref/xpp-data-composite) → [[record-buffers]]
- [X++ extended data types](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-ref/xpp-data-edt) → [[tables-and-table-relations]], [[edts-and-enums]]
- [X++ Primitive data types](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-ref/xpp-data-primitive) → [[xpp-fundamentals]], [[edts-and-enums]]
- [Conversion of operations from set-based to record-by-record](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-ref/xpp-data/xpp-data-perf) → [[xpp-performance]]
- [Select statement](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-ref/xpp-data/xpp-select-statement) → [[tables-and-table-relations]], [[record-buffers]], [[select-and-joins]], [[queries]], [[transactions-and-exceptions]], [[debugging-xpp]], [[xpp-performance]]
- [X++ transactional integrity](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-ref/xpp-data/xpp-transaction) → [[transactions-and-exceptions]]
- [Update data](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-ref/xpp-data/xpp-update) → [[record-buffers]], [[transactions-and-exceptions]], [[xpp-performance]]
- [X++ exception handling](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-ref/xpp-exceptions) → [[transactions-and-exceptions]]
- [Debug X++ code by using the debugger in Visual Studio](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-tools/debug-xpp) → [[transactions-and-exceptions]], [[debugging-xpp]]
- [Add relations to tables through extension](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/extensibility/add-relation) → [[tables-and-table-relations]]
- [Customize through extension and overlayering](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/extensibility/customization-overlayering-extensions) → [[edts-and-enums]]
- [Customize model elements through extension](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/extensibility/customize-model-elements-extensions) → [[edts-and-enums]]
- [Class extension - Method wrapping and Chain of Command](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/extensibility/method-wrapping-coc) → [[xpp-fundamentals]]
- [Choosing the correct extended data type (EDT) for financial dimension foreign keys](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/financial/dimension-fk-edt-usage) → [[edts-and-enums]]
- [Tutorial: Write, deploy, and debug X++ code](https://learn.microsoft.com/en-us/power-platform/developer/unified-experience/finance-operations-debug) → [[debugging-xpp]]
- [Unified developer experience for finance and operations apps](https://learn.microsoft.com/en-us/power-platform/developer/unified-experience/finance-operations-dev-overview) → [[debugging-xpp]]
- [Query class (archived)](https://learn.microsoft.com/en-us/previous-versions/dotnet/api/dynamics.ax.application.query?view=dyn-finops-dotnet) → [[queries]]
- [QueryRun class (archived)](https://learn.microsoft.com/en-us/previous-versions/dotnet/api/dynamics.ax.application.queryrun?view=dyn-finops-dotnet) → [[queries]]
- [Joins (SQL Server)](https://learn.microsoft.com/en-us/sql/relational-databases/performance/joins?view=sql-server-ver17) → [[select-and-joins]]
- [SELECT (Transact-SQL)](https://learn.microsoft.com/en-us/sql/t-sql/queries/select-transact-sql?view=sql-server-ver17) → [[select-and-joins]]
- [TOP (Transact-SQL)](https://learn.microsoft.com/en-us/sql/t-sql/queries/top-transact-sql?view=sql-server-ver17) → [[select-and-joins]]

## Related

[[xpp-fundamentals]], [[tables-and-table-relations]], [[edts-and-enums]], [[record-buffers]], [[select-and-joins]], [[queries]], [[transactions-and-exceptions]], [[debugging-xpp]], [[xpp-performance]]

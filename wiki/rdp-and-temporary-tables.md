---
type: concept
module: Platform / Frameworks
sources: [https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/analytics/prevent-long-running-reports-timing-out, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/analytics/expand-app-suite-report-data-sets, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/analytics/create-nextgen-reporting-solutions]
updated: 2026-12-19
---

# RDP and temporary tables

**One line:** A report data provider (RDP) uses X++ to prepare a dataset, often by populating a temporary table.

## Build a row, then check the dataset

A Contoso report needs an overdue quantity and its unit. For each
eligible line, populate every field of one temporary row. Compare a
two-line fixture with the resulting dataset. Carrying the previous unit
into the next row makes a plausible but incorrect report.

Source rows → calculations → temporary rows → dataset → layout.

## Diagnose a slow report

Microsoft documents two extension points for adding data to a standard
provider's output. A post-handler after processing can enrich the whole
temporary dataset. An inserting event works per row, so a costly lookup
there multiplies with row count. Inspect the available extension points.

For long data preparation, Microsoft's preprocessing migration changes
`SRSReportDataProviderBase` to `SRSReportDataProviderPreProcessTempDB`
and the example table from InMemory to TempDB. Rebuild the provider,
restore the report data source, redeploy and route the output menu item
through the controller. Preprocessing moves preparation ahead of the
Reporting Services call.

## Common mistake and debugging

A TempDB table alone cannot demonstrate preprocessing. Check the actual base class and execution path. Measure data preparation separately from rendering.

## Interview and active recall

- **Interview:** When would you use the post-handler? When enrichment can run once over the completed dataset.
- **Recall:** Which two metadata choices would you inspect before diagnosing a timeout?

## Microsoft Learn

- [Help prevent long-running reports from timing out](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/analytics/prevent-long-running-reports-timing-out)
- [Expand Application Suite report data sets](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/analytics/expand-app-suite-report-data-sets)
- [Create reporting solutions](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/analytics/create-nextgen-reporting-solutions)

## Related

- [[ssrs-reports]]
- [[xpp-performance]]
- [[learn-interfaces]]

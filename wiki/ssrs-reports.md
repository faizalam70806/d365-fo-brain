---
type: concept
module: Platform / Frameworks
sources: [https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/analytics/create-nextgen-reporting-solutions, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/analytics/prevent-long-running-reports-timing-out, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/analytics/extend-report-menu-items, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/analytics/expand-app-suite-report-data-sets]
updated: 2026-12-19
---

# SSRS reports

**One line:** SQL Server Reporting Services (SSRS) renders paginated documents from report data and a design.

## Trace a printable vendor list

A buyer needs repeatable page headings and one row per open delivery
line. Define the row grain and parameter semantics before formatting.
A **dataset** is the collection of fields and rows the design consumes.

```mermaid
flowchart LR
  M[Output menu item] --> C[Controller for this design]
  C --> P[Parameters]
  P --> D[Report data provider]
  D --> S[Dataset]
  S --> R[SSRS layout and rendering]
```

This diagram shows one controller and provider design. A query-based
report is another option. A UI builder can customize the parameter pane
when basic designer settings are insufficient.

## Isolate a wrong total

Use two lines for one vendor and one for another. Filter to the first
vendor and count dataset rows before rendering. If two arrive and only
one prints, inspect grouping, visibility and the deployed design.
If all three arrive, trace the parameter and provider filter first.
Keep quantities with different units in separate groups.

## Common mistake and debugging

Editing the layout cannot recover missing source rows. Record the active menu target and count rows at the provider boundary before changing the report.

## Interview and active recall

- **Interview:** Why might an old design still print? The caller may target another design or deployment may be stale.
- **Recall:** At which boundary would you separate filtering from grouping errors?

## Microsoft Learn

- [Create reporting solutions](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/analytics/create-nextgen-reporting-solutions)
- [Help prevent long-running reports from timing out](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/analytics/prevent-long-running-reports-timing-out)
- [Extend report menu items to redirect user navigation](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/analytics/extend-report-menu-items)
- [Expand Application Suite report data sets](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/analytics/expand-app-suite-report-data-sets)

## Related

- [[rdp-and-temporary-tables]]
- [[menu-items]]
- [[data-contracts]]
- [[learn-interfaces]]

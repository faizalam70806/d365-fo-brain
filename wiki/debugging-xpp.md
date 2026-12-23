---
type: howto
module: Platform / X++
sources: [https://learn.microsoft.com/en-us/power-platform/developer/unified-experience/finance-operations-debug, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-tools/debug-xpp, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-ref/xpp-data/xpp-select-statement, https://learn.microsoft.com/en-us/power-platform/developer/unified-experience/finance-operations-dev-overview]
updated: 2026-12-19
---

# Debugging X++

**One line:** A breakpoint pauses a running path so you can inspect inputs, state and the caller.

## A customer exists but the branch never runs

Use the read in [[record-buffers]]. Predict the customer account and
company before starting. A reproducible test includes a second account
you expect to be missing.

1. Set a breakpoint before the select. Verify that the deployed code
   matches the build and that you attached to the intended execution.
2. Check company and user in the debugger context. Step over the select.
3. In Locals inspect the identifier and account. Compare both with
   the field list. An omitted field can remain at its default.
4. Follow the branch. Use the call stack to find the caller that supplied
   the input. Check the Infolog for messages and the transaction level
   if this is part of a write.
5. Repeat the missing case, then rerun both after the smallest correction.

## Keep a useful trace

Record expected value → actual value → first divergent statement →
caller → retest result. For a cloud development environment follow its
deploy and debug workflow before interpreting an unhit breakpoint.

## Common mistake and debugging

A missed breakpoint proves little about a query. First establish that the entry point ran and matching symbols loaded. Avoid retaining personal data in screenshots.

## Interview and active recall

- **Interview:** Why stop before the read? It distinguishes wrong inputs from an unexpected result.
- **Recall:** What would you inspect if the account is correct but the group looks blank?

## Microsoft Learn

- [Debug X++ code by using the debugger in Visual Studio](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-tools/debug-xpp)
- [Select statement](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-ref/xpp-data/xpp-select-statement)
- [Unified developer experience for finance and operations apps](https://learn.microsoft.com/en-us/power-platform/developer/unified-experience/finance-operations-dev-overview)

## Related

- [[record-buffers]]
- [[transactions-and-exceptions]]
- [[learn-language]]
- [[xpp-performance]]

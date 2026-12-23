---
type: concept
module: Platform / X++
sources: [https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/user-interface/form-styles-patterns, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/extensibility/customize-model-elements-extensions, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/extensibility/add-relation]
updated: 2026-12-19
---

# Forms and form patterns

**One line:** A form presents data and actions. A pattern guides its structure, control properties and layout.

## Start with the user's task

A buyer maintains a short list of reasons. Compare a Simple List with
a list and details layout if each reason also needs several groups of
settings. Decide what users must compare side by side before selecting
the pattern.

Task → form pattern → containers and controls → data bindings → test.
A **binding** connects a control to data. A **subpattern** guides just
one container, for example a group inside a FastTab.

## Trace a blank field

1. Confirm the expected row through the form data source.
2. Check which data source and field the control uses.
3. Compare the bound value with the displayed value and inspect
   relevant validation or selection events.
4. Inspect the designer's pattern guidance for missing required controls
   or incorrectly nested containers. Retest at a different window width.

Use a form extension for additions to an existing screen. In the Learn
rental example, a control click, a field validation and a data source
write have separate event signatures.

## Common mistake and debugging

Choosing a custom layout to silence a pattern warning can mask a missing group. Resolve the first structural mismatch and verify keyboard and narrow-window use separately.

## Interview and active recall

- **Interview:** Can a form pattern enforce a business rule on imports? Its scope is the UI. Check the shared validation path.
- **Recall:** What evidence separates a wrong binding from a missing row?

## Microsoft Learn

- [Form styles and patterns](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/user-interface/form-styles-patterns)
- [Customize model elements through extension](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/extensibility/customize-model-elements-extensions)
- [Add relations to tables through extension](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/extensibility/add-relation)

## Related

- [[menu-items]]
- [[event-handlers]]
- [[learn-extension]]
- [[queries]]

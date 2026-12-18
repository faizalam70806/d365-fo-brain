---
type: concept
module: Platform / X++ extensibility
sources: [https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-tools/debug-xpp, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/extensibility/customization-overlayering-extensions, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/extensibility/method-wrapping-coc, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-ref/xpp-events, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/extensibility/customize-model-elements-extensions]
updated: 2026-12-19
---

# Event handlers

**One line:** static methods that run automatically when a standard
event fires (a method is called, a record is inserted, a form opens),
letting you react without changing the original code.

## Which event can see the business fact?

A buyer clicks a button. An import never clicks it. If both paths should
check a record, start at the shared table validation and prove that each
path raises the event. A control click alone only tells you about the UI.

| Extension point | Documented example | What to inspect |
| --- | --- | --- |
| Method | `PreHandlerFor` or `PostHandlerFor` | Arguments in `XppPrePostArgs`, return value after execution |
| Table | `DataEventHandler` with `DataEventType::ValidatedWrite` | Record and validation result |
| Form control | `FormControlEventHandler` with `FormControlEventType::Clicked` | Sender and click arguments |
| Form data source | `FormDataSourceEventHandler` with `FormDataSourceEventType::ValidatingWrite` | Current form record and cancellation |
| Delegate | `SubscribesTo` | Publisher's declared parameter list |

## Trace a post-handler

Publisher runs → post-handler reads its result → control returns.
Untested X++ fragment using the Learn publisher example, inside a handler class.
Check the actual method's return type before assigning it.

```xpp
[PostHandlerFor(classStr(MyClass2), methodStr(MyClass2, publisher))]
public static void inspectResult(XppPrePostArgs _args)
{
    int result = _args.getReturnValue();
}
```

Pre/post hooks are sensitive to changes in the publisher signature. Prefer
a suitable published delegate when available. Use **Copy event handler method** on the intended event in Visual Studio.
Break inside the generated stub and inspect the call stack and sender.
Use **Find event handlers** to check other subscribers. Framework events
can invoke several handlers in the caller's transaction. Do not depend
on order or treat a notification as proof of commit.

## Interview and recall

Why choose [[chain-of-command]] for work around a method? A wrapper
can keep state across `next` and use accessible protected members.
Check `[Hookable(false)]` before designing a pre/post handler or wrapper.
From memory, name two paths to a write and the event you would test on both.

## Related

- [[chain-of-command]]
- [[extensions-vs-overlayering]]
- [[transactions-and-exceptions]]
- [[edts-and-enums]]
- [[forms-and-patterns]]
- [[learn-extension]]

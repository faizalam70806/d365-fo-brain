---
type: concept
module: Platform / X++ extensibility
sources: [https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/extensibility/customization-overlayering-extensions, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/extensibility/method-wrapping-coc]
updated: 2026-12-05
---

# Event handlers

**One line:** static methods that run automatically when a standard
event fires (a method is called, a record is inserted, a form opens),
letting you react without changing the original code.

> [!note] Needs a source
> The attribute names and code below are **[general knowledge]**, not
> yet confirmed from a source. Add the Microsoft Learn page on event
> handlers to `raw/` and run `/ingest` to verify them.

## Verified from sources

- Framework events are **multicast**: all handlers run, in **no
  guaranteed order**, inside the base method's transaction
  ([[extensions-vs-overlayering]]).
- `[Hookable(false)]` on a method blocks pre/post handlers (and
  [[chain-of-command]]).
- In Visual Studio, the **Events** node on a table or form lists its
  events; right-click → **Copy event handler method** gives you a ready
  stub, and **Find event handlers** shows who subscribes.

## Kinds of handlers [general knowledge]

| Kind | Attribute | Typical use |
| :--- | :--- | :--- |
| Pre-handler | `[PreHandlerFor(classStr(C), methodStr(C, m))]` | Check or change arguments before a method |
| Post-handler | `[PostHandlerFor(classStr(C), methodStr(C, m))]` | Read or change the return value after |
| Table data event | `[DataEventHandler(tableStr(T), DataEventType::Inserted)]` | React to insert/update/delete/validate |
| Form event | `[FormEventHandler(formStr(F), FormEventType::Initialized)]` | React to form lifecycle |
| Delegate | `[SubscribesTo(classStr(C), delegateStr(C, d))]` | Hook a point Microsoft exposed on purpose |

```xpp
class MyCustTableHandlers
{
    [PostHandlerFor(classStr(MyBaseClass), methodStr(MyBaseClass, doSomething))]
    public static void MyBaseClass_Post_doSomething(XppPrePostArgs _args)
    {
        int result = _args.getReturnValue();
        // react to the result
    }
}
```

## CoC or event handler?

[general knowledge] Prefer [[chain-of-command]] when you need access to
protected members, or need to run code both before and after in one place.
Event handlers suit loosely coupled reactions and delegates that
Microsoft provides as official extension points.

## Related

- [[chain-of-command]]
- [[extensions-vs-overlayering]]

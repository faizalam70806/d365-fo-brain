# X++ extensibility cheat sheet

*Built from: [[chain-of-command]], [[extensions-vs-overlayering]],
[[event-handlers]], [[data-entities]]. Updated 2026-12-05.*

## Golden rule

Never change Microsoft's code. Put yours in **your own package**
(*Create model* → **Create new package**) and *extend*.

## Chain of Command in 10 seconds

```xpp
[ExtensionOf(classStr(MyBaseClass))]      // tableStr / formStr for others
final class MyBaseClass_Extension         // final + _Extension
{
    public int doSomething(int _value)    // same signature, no defaults
    {
        // before
        int result = next doSomething(_value);   // top-level only
        // after
        return result;
    }
}
```

| ✅ Can wrap | ❌ Can't wrap |
| :--- | :--- |
| public / protected methods | private methods |
| static methods (not on forms) | constructors |
| `final` methods marked `[Wrappable(true)]` | methods marked `[Hookable(false)]` or `[Wrappable(false)]` |
| table, data entity, form methods | `next` inside `if` / loops / after `return` |

Form pieces: `formdatasourcestr(F, DS)`, `formdatafieldstr(F, DS, Fld)`,
`formControlStr(F, Ctrl)`, each in its own extension class.

## Event handlers *(attribute names: general knowledge, verify)*

| Want to… | Use |
| :--- | :--- |
| Run before / after a method | `[PreHandlerFor]` / `[PostHandlerFor]` + `XppPrePostArgs` |
| React to insert / update / delete | `[DataEventHandler(tableStr(T), DataEventType::Inserted)]` |
| React to a form opening | `[FormEventHandler(formStr(F), FormEventType::Initialized)]` |
| Hook an official extension point | `[SubscribesTo(classStr(C), delegateStr(C, d))]` |

Handlers are multicast, unordered, and run in the caller's transaction.
Get a stub fast: **Events node → right-click → Copy event handler method**.

## What can be extended

Tables · views / data entities · enums (`IsExtensible = True`) · EDTs ·
queries · menus · security roles and duties · labels · forms.

⚠️ Never rely on an extensible enum's **integer value**.

## Data entities quick facts

- Two switches: **Enable public API** (OData) and **Enable data
  management capabilities** (staging table, bulk import/export).
- Five categories: Parameter → Reference → Master → Document → Transaction.
- Entity missing? Data management → Framework parameters → Entity
  settings → **Refresh entity list**.

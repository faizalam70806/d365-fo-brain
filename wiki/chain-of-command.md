---
type: concept
module: Platform / X++ extensibility
sources: [https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/extensibility/method-wrapping-coc, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/extensibility/customization-overlayering-extensions]
updated: 2026-12-23
---

# Chain of Command (CoC)

**One line:** a way to add your own logic before and/or after a standard
method by *wrapping* it in an extension class, without changing Microsoft's
code.

## A business reason to wrap

Contoso wants an extra credit check whenever a standard method confirms
an order. Wrapping that method runs the check for every caller of it. The
standard logic still runs, because the wrapper calls `next`.

## How it works

You write a class that says "I extend class X". Inside it, you redeclare a
method with the **same signature** as the base method and call
`next <method>(...)`. Code above `next` runs before the standard logic; code
below it runs after. Several extensions can wrap the same method; they
form a chain, and each `next` passes control along it.

Untested X++ template. Substitute the real target and signature.

```xpp
[ExtensionOf(classStr(DemoBaseClass))]
final class DemoBaseClass_Extension
{
    public int doSomething(int _value)
    {
        // runs BEFORE standard logic
        int result = next doSomething(_value);
        // runs AFTER standard logic
        return result;
    }
}
```

For tables and data entities the attribute uses `tableStr(...)`; for forms
`formStr(...)`.

## Rules to remember

- The extension class must be **`final`**; the convention is the
  `_Extension` suffix.
- Leave default parameter values **out** of the wrapper's signature.
- `next` must be a **top-level statement**: not inside `if`, `while`,
  `for` or `do-while`, not after a `return`, not inside a logical
  expression. Since Platform update 21 it may be inside
  `try`/`catch`/`finally`. A method explicitly marked `[Replaceable]`
  relaxes the unconditional call rule. Never rely on wrapper order.
- You can wrap **public and protected** methods on classes, tables, data
  entities and forms. Private methods can't be wrapped.
- **Static** methods can be wrapped (repeat the `static` keyword), except
  on forms.
- **Constructors can't be wrapped.** An extension class's own `new` must
  be public with no parameters.
- `final` methods can only be wrapped if marked `[Wrappable(true)]`;
  `[Wrappable(false)]` stops a public method being wrapped.
- `[Hookable(false)]` blocks CoC **and** pre/post
  [[event-handlers]].
- **Forms:** each nested element needs its own extension class:
  `formdatasourcestr(Form, DataSource)`,
  `formdatafieldstr(Form, DataSource, Field)`,
  `formControlStr(Form, Control)`. Only methods that exist on the base
  nested type can be wrapped.
- Needs Platform update 9+; wrapping form-nested types needs PU16+.

## Why it matters

CoC is the main tool of the extension model that replaced overlayering
(see [[extensions-vs-overlayering]]). Your code lives in your own
[[models-and-packages|model]], so Microsoft updates don't overwrite it.

## Common mistake and debugging

Putting `next` inside an `if` skips standard logic on some paths and is
not allowed for an ordinary method. If a wrapper never runs, check the
exact signature, the `ExtensionOf` target, and `[Hookable(false)]` or
`[Wrappable(false)]` on the method. Then break in the wrapper and read the
call stack.

## Interview and active recall

- **Interview:** When would you choose a wrapper over a pre/post handler? When you need local state on both sides of `next` or access to protected members.
- **Recall:** Name three kinds of method you cannot wrap.

## Related

- [[extensions-vs-overlayering]]
- [[event-handlers]]
- [[data-entities]] (entity methods can be wrapped too)
- [[models-and-packages]]
- [[learn-extension]]
- [[xpp-fundamentals]]

---
type: concept
module: Platform / X++
sources: [https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/extensibility/method-wrapping-coc, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-ref/xpp-classes-methods, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-ref/xpp-data-primitive]
updated: 2026-12-19
---

# X++ fundamentals and objects

**One line:** X++ classes put business rules in methods and store state in fields.

## One decision, two callers

A Contoso buyer wants a warning when an order is more than three days late.
A form and a nightly scan can ask the same question. A class describes the
behavior. An **object** is one instance, with its own instance fields.
A static method belongs to the class and needs no object to hold the inputs.

Untested X++ teaching fragment inside your own class. Both the rule and
method name are invented for this exercise, with no standard API implied.

```xpp
public static boolean needsReview(int _daysLate, int _graceDays)
{
    return _daysLate > _graceDays;
}
```

Caller supplies two integers → method compares them → caller decides how
to display or save the Boolean result. For inputs (3, 3) expect false.
For (4, 3) expect true. Keep display code outside the rule.

## When state matters

Use an instance if separate evaluations must hold different accumulated
values. Inheritance lets a subclass specialize a base class. For an
existing Microsoft method, first examine [[chain-of-command]] and the
available extension points.

## Common mistake and debugging

A test at day ten misses an accidental `>=`. Break on the return, inspect both arguments and step back to the caller to verify their order.

## Interview and active recall

- **Interview:** Why is this method easy to test? Every input is explicit and there is no database write.
- **Recall:** Which two inputs distinguish a strict cutoff from an inclusive one?

## Microsoft Learn

- [Classes and methods](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-ref/xpp-classes-methods)
- [X++ Primitive data types](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-ref/xpp-data-primitive)

## Related

- [[edts-and-enums]]
- [[systest-framework]]
- [[chain-of-command]]
- [[learn-language]]
- [[sysoperation-framework]]

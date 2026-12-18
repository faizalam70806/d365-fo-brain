---
type: concept
module: Platform / Frameworks
sources: [https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-ref/xpp-classes-methods, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/business-events/business-events-dev-doc, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/analytics/create-nextgen-reporting-solutions, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-ref/xpp-attribute-classes]
updated: 2026-12-19
---

# Data contracts

**One line:** A data contract names the values a producer and consumer agree to exchange.

## Follow one parameter

A Contoso report optionally filters by vendor. Agree what blank means
before writing the query. In this exercise blank means all permitted
vendors. The field on the dialog, the contract value and the applied
filter must agree.

Dialog → parameter method → contract value → report logic → selected rows.

## Read an attribute

An attribute attaches metadata to code. The Learn business event
example marks a class with `[DataContract]` and identifies members
with `DataMember`. A member's external name is visible to consumers.
The business event description attribute in that example belongs to
that framework. Avoid copying it into unrelated reports.

Untested X++ teaching fragment for a parameter method inside a synthetic custom
contract class with an existing string field `filterText`.

```xpp
[DataMember('FilterText')]
public str parmFilterText(str _value = filterText)
{
    filterText = _value;
    return filterText;
}
```

Test setting a value, reading without an argument and explicitly clearing
the value. Check existing consumers before renaming an exposed member.

## Common mistake and debugging

A default that silently restores an old value can defeat a cleared filter. Inspect the input at the parameter method and again where the selection is built.

## Interview and active recall

- **Interview:** Why test blank separately? It has agreed business semantics and can change the size of the result.
- **Recall:** Which name in the fragment is visible to a contract consumer?

## Microsoft Learn

- [Business events developer documentation](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/business-events/business-events-dev-doc)
- [Create reporting solutions](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/analytics/create-nextgen-reporting-solutions)
- [X++ attribute classes](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-ref/xpp-attribute-classes)

## Related

- [[ssrs-reports]]
- [[sysoperation-framework]]
- [[learn-interfaces]]

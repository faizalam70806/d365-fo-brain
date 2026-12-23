---
type: concept
module: System administration / Security
sources: [https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/sysadmin/role-based-security, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/sysadmin/security-architecture, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/extensibility/customization-overlayering-extensions]
updated: 2026-12-23
---

# Security: roles, duties, privileges

**One line:** users get **roles**. Roles can contain **duties**, which group
**privileges**. Privileges grant **permissions** on objects.

## The hierarchy

```
User
 └─ Role            e.g. Accounts payable clerk
     └─ Duty        e.g. Maintain bank transactions
         └─ Privilege   e.g. Generate deposit slips, Cancel payments
             └─ Permissions on securable objects
                (menu items, tables, fields, forms, server methods)
```

- **Entry points** = menu items, web content items, service operations.
  Privileges grant access through them.
- Prefer **duties** when assigning access to roles. Direct privilege
  assignment is possible. A duty can belong to many roles.
- **Role hierarchy:** a parent role inherits its child roles' duties,
  privileges and conditions. Standard sample roles are *not* arranged in
  a hierarchy by default.

## Beyond roles

- **Data security policies** restrict *which records* a role sees (e.g. by
  organization), and access to current, past and future periods.
- **Automatic role assignment** rules can grant roles based on, for
  example, HR positions.
- **Segregation of duties:** put conflicting duties in separate roles
  (e.g. create vendor vs pay vendor). Example in [[procure-to-pay]].
- After a service update: review standard roles, audit, test in a
  sandbox, update custom roles.

## Developer angle

Roles and duties are extensible elements
([[extensions-vs-overlayering]]): add your new menu item's privilege to
a duty through an extension rather than editing the standard one.

## Trace an access problem

Microsoft Entra identity → provisioned user → effective roles → entry
point and access level → applicable record restrictions. Extensible data
security (XDS) policies can restrict rows. Test as the intended user with
two known records in the correct company. Compare a missing entry point
with a visible list missing one row. Check all assigned roles before
claiming an operation is denied. See [[menu-items]].

## Interview and active recall

- **Interview:** A user opens the list but one record is missing. Where do you look? Record restrictions such as a data security policy, after checking the company.
- **Recall:** Put these in order from user to object: privilege, role, permission, duty.

## Related

- [[extensions-vs-overlayering]]
- [[procure-to-pay]]
- [[architecture-and-development]]
- [[learn-extension]]
- [[odata-and-data-management]]

---
type: concept
module: System administration / Security
sources: [https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/sysadmin/role-based-security]
updated: 2026-12-05
---

# Security: roles, duties, privileges

**One line:** users never get access directly. They get **roles**; roles
contain **duties**; duties contain **privileges**; privileges grant
**permissions** on objects.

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
- Assign **duties to roles**, not privileges directly. A duty can belong
  to many roles.
- **Role hierarchy:** a parent role inherits its child roles' duties,
  privileges and conditions. Standard sample roles are *not* arranged in
  a hierarchy by default.

## Beyond roles

- **Data security policies** restrict *which records* a role sees (e.g. by
  organization), and access to current, past and future periods.
- **Automatic role assignment** rules can grant roles based on, for
  example, HR positions.
- **Segregation of duties:** put conflicting duties in separate roles
  (e.g. create vendor vs pay vendor) to support SOX, IFRS and FDA
  compliance. Example in [[procure-to-pay]].
- After a service update: review standard roles, audit, test in a
  sandbox, update custom roles.

## Developer angle

Roles and duties are extensible elements
([[extensions-vs-overlayering]]): add your new menu item's privilege to
a duty through an extension rather than editing the standard one.
[general knowledge] Admins manage them under **System administration →
Security → Security configuration**.

## Related

- [[extensions-vs-overlayering]]
- [[procure-to-pay]]

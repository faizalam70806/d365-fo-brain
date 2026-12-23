---
type: concept
module: Platform / X++
sources: [https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/dev-ref/xpp-compile-time-functions, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/analytics/extend-report-menu-items, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/sysadmin/security-architecture, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/analytics/prevent-long-running-reports-timing-out, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/extensibility/customization-overlayering-extensions]
updated: 2026-12-19
---

# Menu items

**One line:** A menu item gives navigation a named target and can serve as a security entry point.

## Follow a report request

A Contoso user chooses Print on an existing screen. The displayed label
can stay the same while an extended menu item redirects the target.
Trace the reference, the target object and the design independently.

```mermaid
flowchart LR
  A[User command] --> B[Menu item]
  B --> C{Entry point access}
  C -->|Allowed| D[Report or controller]
  C -->|Denied| E[Stop]
  D --> F[Selected design]
```

## Identify the reference

The X++ compile-time helpers distinguish display, action and output
references. These untested fragments use Microsoft's example names.
Verify availability in your model before use.

```xpp
str displayName = menuItemDisplayStr(Address);
str actionName = menuItemActionStr(AssetCopy);
str outputName = menuItemOutputStr(AssetBarcode);
```

Resolving a name at compile time grants no runtime permission.

## Design review

For a report extension, list every caller meant to receive the new
design. Redirect a shared menu item only if that scope is correct.
A controller can coordinate report execution. Microsoft's preprocessing
walkthrough redirects the **output** menu item to the controller.

Test from each affected screen using the intended role. Record the
menu item name, its target and the first application code reached.

## Common mistake and debugging

A correct caption can hide a stale target. Compare the target metadata with the selected report design before changing permissions. Reproduce with a restricted user.

## Interview and active recall

- **Interview:** Why might a redirect affect two screens? Both may reference the same menu item.
- **Recall:** Which three pieces of evidence distinguish an access failure from a wrong design?

## Microsoft Learn

- [Extend report menu items to redirect user navigation](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/analytics/extend-report-menu-items)
- [Security architecture](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/sysadmin/security-architecture)
- [Help prevent long-running reports from timing out](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/analytics/prevent-long-running-reports-timing-out)
- [Customize through extension and overlayering](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/extensibility/customization-overlayering-extensions)

## Related

- [[security-roles-duties-privileges]]
- [[ssrs-reports]]
- [[forms-and-patterns]]
- [[learn-extension]]

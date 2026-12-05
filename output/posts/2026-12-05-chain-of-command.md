# Draft: Chain of Command

*From [[chain-of-command]] and [[extensions-vs-overlayering]]. Draft only:
edit before posting.*

## X thread

**1/**
Learning Dynamics 365 F&O this month. First big idea: you never edit
Microsoft's code. You *wrap* it.

That's Chain of Command (CoC). Here's how it clicked for me 🧵

**2/**
Old way: overlayering. Copy the standard code into a higher layer and
change it. Every upgrade = merge pain.

New way: extensions. Your code lives in its own package and compiles
separately. Upgrades don't touch it.

**3/**
CoC in X++ is just this:

```
[ExtensionOf(classStr(MyClass))]
final class MyClass_Extension
{
  public void run()
  {
    // before
    next run();
    // after
  }
}
```

**4/**
`next` hands control to the standard method (or the next extension in the
chain). Code above it runs before, code below runs after.

**5/**
Rules that tripped me up:
• class must be `final`
• same signature, but drop default values
• `next` can't sit inside an if or a loop
• private methods and constructors can't be wrapped

**6/**
I'm building a second brain in Obsidian + Claude Code for everything I
learn about D365. Every page cites its Microsoft Learn source.

Repo coming soon. What D365 topic confused you most when you started?

---

## LinkedIn

This week I started learning Dynamics 365 Finance & Operations
development, and the first concept that changed how I think was **Chain
of Command**.

In D365 you don't modify Microsoft's code. You write an extension class
that wraps a standard method, add your logic before or after a single
`next` call, and leave the original untouched. Because extensions live in
their own package, Microsoft's updates don't overwrite your work. That's
the main reason the old overlayering approach has been replaced.

The rules took me a while: the class must be final, `next` has to be a
top-level statement (not inside an if or loop), and private methods and
constructors can't be wrapped.

I'm keeping all of this in a linked knowledge base built with Obsidian
and Claude Code, where every note cites its Microsoft Learn source.

If you work with D365: what's one extensibility rule you wish you'd
learned earlier?

#Dynamics365 #ERP

---
name: implement-prototype
description: Use when building UI code from a mockup, prototype, screenshot or design file — "build this screen", "implement the prototype", "make it look like the mockup" — so the code takes the prototype's layout and the product's own theme and components.
---

# Implement a prototype

The user's own `CLAUDE.md` and rules come first, then the repository's `CLAUDE.md`, then the
prompt, then this plugin, then superpowers' defaults.

A prototype says what goes where; the product's theme and components say how it looks.

1. **Take the structure**: layout, order, hierarchy, labels and states. No prototype yet → make
   one with `ui:mockups` first, from the product's theme.
2. **Map every style value** (color, font, size, spacing, radius, shadow) to a theme token, and
   every part to an existing component. Never copy a raw value from the prototype.
3. **A style the product lacks becomes a theme variant** (a token or a component variant in the
   theme, and in the design-system folder with a `usage` note), never an inline value. Say what
   was added.
4. **Check it**: open the built screen beside the prototype (`ui:demo-walk` when one is due) and
   list what differs and why.

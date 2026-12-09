---
name: mockups
description: Use when making a mockup, wireframe, screen sketch or clickable prototype of a product's UI — while brainstorming, shaping a story or slice, or answering "what would this look like" — and when a mockup showed a dialog, page or flow the app doesn't have, or a look that isn't the product's.
---

# Mockups

A picture removes ambiguity between agent and user: a mockup is the app as it would be after the
change, showing the screen the user already knows with only the asked-for change applied.

The user's own `CLAUDE.md` and rules come first, then the repository's `CLAUDE.md`, then the
prompt, then this plugin, then superpowers' defaults.

- Mockups, prototypes, screenshots and design-system pages stay private until the user says who sees them.

Two sources make a mockup true: **today's code** decides the pattern (where the action lives,
and whether it is a dialog, an inline form, a tab, a page, a row action or a menu); **the design
system** decides the look.

## Steps

1. **Find the design system**: the `design-system/` folder or the path the repo names (format in
   the `design-system` skill's `references/format.md`). None → say so and offer `ui:design-system`
   first; if the user declines, build from the code's own CSS variables and say that in the basis.
   Never invent colors, fonts or radii.
2. **Look up today, per surface.** For each screen or action the mockup touches, search the code
   for the action's verb and the entity's name, and read enough to know the container, what
   triggers it and where, its fields and buttons in order with their labels, and which states
   show it. The design system's `screens.md` says how a user reaches a screen.
3. **Write the basis** before drawing, one line per surface:
   `<surface>: <container> at <file>:<line>. Change: <what the mockup changes>`.
   A surface the app doesn't have yet gets `new: <where it attaches>` in place of the file.
4. **Keep today's pattern.** Change what was asked inside the container the app already uses.
   When the ask or the user questions the container, show a second option beside today's,
   labelled "changes the pattern".
5. **Build.** Write a body file per page (first line is the title; layout in
   `references/page-shape.md`), drawing the app with the design system's `<prefix>-*` classes and
   token variables; copy a component's markup from its `preview.html`. A part the design system
   lacks gets page CSS in the body's own `<style>` on token variables only. Then run
   `python3 <this skill's dir>/scripts/build_mock.py <design-system dir> <out dir> <body>...`.
   It fails on an undefined variable, an unknown prefixed class or icon: fix the body, never the
   check. Without a design system folder, write the page by hand from the code's CSS.
6. **Look at it** in a browser when one is available, and check the basis lines match the picture.

A **prototype** is the same pages linked to each other (plain `<a href>` between built pages),
still built by the script.

Output goes to a local folder (the work's planning folder when there is one). Hand it over with
its path and the basis lines, and say it stays private until the user says who sees it. Where it
is shown next is the caller's or the user's choice: a brainstorming visual companion, the file,
or a private artifact page only when the user asks.

## Common mistakes

| Mistake | Instead |
| :- | :- |
| A confirm dialog because the action feels important | The container comes from the code (step 2) |
| Mocking from the ticket text alone | The ticket says what changes; the code says where and in what container |
| A generic framework look (default blue, default font) | Tokens and classes from the design system |
| Copying a Known gap into the mockup | Build to the README rules; Known gaps are bugs |
| A new component for an existing pattern | Reuse the design system's; a new one only for a surface marked `new:` |
| Redrawing the page from imagination | Start from the real screen and change only the asked part |

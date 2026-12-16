---
name: design-system
description: Use before mockups, prototypes or UI work in a product that has no design system yet (including a new product with no UI or brand identity), or whose design system may have drifted from the code — to make, start or reuse one, so mockups and code share one theme — and when asked to create, refresh, audit or document a design system, theme, tokens or component rules. The design system is a folder in the repo, `design/system/`.
---

# Design system

A picture removes ambiguity between agent and user only if it looks like the product: mockups and
code share one theme through this folder.

The user's own `CLAUDE.md` and rules come first, then the repository's `CLAUDE.md`, then the
prompt, then this plugin.

- Mockups, prototypes, screenshots and design-system pages stay private until the user says who sees them.
- The user signs in. Never type a password or guess an account.
- No personal data in a saved screenshot: use seed or demo data, or crop it out.

## Where it lives

`design/system/`, unless the repo's `CLAUDE.md` or the user names another path. Its format is in
`references/format.md`; follow it exactly, since `mockups` builds pages from it.

**The brand is separate.** `brand/` at the repo root is the product's identity, files the product
ships: logo, favicon, the theme's `tokens.css`. `design/system/` describes how to build screens
with it, and ships nothing. A product whose theme is already in its code needs no `brand/`.

## First: make or reuse

1. Look for the folder (`design/system/`, the named path, a `design-system.json` anywhere).
2. Found → this is a **refresh** of it. Found at a path nobody named → the refresh also moves it to
   `design/system/` with `git mv` and fixes what links to it.
3. Not found → ask the user, with the reason (mockups and code should share one theme):
   - **make** a new one from the code and the running app;
   - **reuse** one that exists elsewhere (another path, a published page, a design file): bring it
     into the folder format;
   - **skip**: mockups build from the code's own CSS and say so.
4. Not found and no UI code to take it from (a new product) → **start one**, below.

## Start one

Small first, grown as screens need it; never a blocking piece of work.

1. Ask what the product is, who uses it, and any colors, logo or sites it should feel like.
2. Offer two or three directions, each a name, a one-line feel, a palette (one accent, neutral
   surfaces, a status set), display and body fonts, a radius, a spacing step and the kind of logo
   that suits it (`references/brand-kit.md`). Recommend one and say why.
3. On the user's pick, write the brand kit's first pass (`references/brand-kit.md`), then the
   design-system folder from it in the `references/format.md` format: its tokens (every group
   present, empty ones included) and the components the first mockup needs (button, input,
   card, page shell).
4. Each later mockup or screen that needs a token or component adds it here, with its `usage`
   note; show the user what was added.

## Make or refresh

Three sources, in this order of authority:

- **The code wins on values**: theme modules, CSS custom properties, Tailwind or framework
  config. Keep the code's names for tokens.
- **The running app wins on which patterns are real**: measure it with `scripts/probe.js` and
  `scripts/aggregate.py` (loop in `references/refresh.md`). No browser tool → work from the code
  alone and record "running app not measured" under Known gaps.
- **The existing design system** keeps a rule only where neither of the others contradicts it.

Then:

- Record each decision in a reconcile table (`references/refresh.md`) before editing files.
- Keep every existing `usage` note; write one for each new token, saying when to use it.
- What the app renders that the code's scale doesn't allow (an off-scale radius, a stray font) is
  a **Known gap** in `README.md`, never a token.
- Write `design-system.json` last.
- **Draft, then confirm:** show the user what changed (tokens added, changed, removed; components;
  screens; gaps) and keep the change only on their word. A refresh that looks safe is no exception.
- Publishing the folder as a private artifact page is optional and only on request; the folder
  stays the canonical copy.

# Refresh: measuring, reconciling, reporting

## Measure the running app

Needs a browser tool (Claude in Chrome or Playwright MCP) and the app running (the repo's own run
skill, else the built-in `run` skill, else ask). The user signs in first. `<scratch>` below is the
work's planning folder if there is one, else the session's scratchpad; probe output never goes in
the design system.

1. Seed routes from the app's router or navigation; on each page, collect same-origin links to find
   more. Keep one screen per distinct page type, not one per record.
2. Per screen at a fixed viewport (1440×900): navigate, wait for the page to settle, screenshot
   into `shots/<name>.png`, run `scripts/probe.js` in the page and save its JSON as
   `<scratch>/probes/<name>.json`. The file is a function: Claude in Chrome's `javascript_tool`
   needs it called, `(<probe.js>)()`; Playwright's `browser_evaluate` takes it as the `function`.
   `javascript_tool` cuts long output, so keep the result in the page
   (`window.__p = JSON.stringify((<probe.js>)())`) and read it in slices of about 700 characters.
3. `python3 scripts/aggregate.py <scratch>/probes/*.json > <scratch>/aggregate.json`. The stderr lists
   the most used radius, colors, fonts, shadows, gaps and paddings; the JSON holds per-component
   style signatures, where several signatures for one component mean drift.
4. Drop shots of error pages, loading states, duplicates and anything with personal data.

## Reconcile table

One row per area (palette, type scale, spacing, radius, shadow, each component), written before
any file changes:

| Area | Design system says | Code says | App renders | Decision |
| :- | :- | :- | :- | :- |

Decision is one of: keep, update from code, add, remove, Known gap.

## Captions for screens.md

For many screens, brief a subagent:
it reads each shot, and writes per screen `{name, title (2–5 words), route (ids as {placeholders}),
where (one sentence: how a user gets there), shows (one or two sentences, in the design system's
component names)}`. It describes only what is visible and flags error pages, loading states,
overlays, titles that don't match the page, and personal data.

## Report to the user

1. **Folder:** its path, and the commit the code was read at.
2. **Changed:** tokens (changed, new, removed), components updated or added, screens added,
   removed or visibly changed.
3. **Known gaps:** the list as it now stands, new ones marked new and fixed ones marked fixed.
4. **Left out:** screens dropped and why.
5. **Question:** keep these changes?

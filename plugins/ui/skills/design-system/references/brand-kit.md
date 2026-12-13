# Brand kit

What "Start one" writes for a new product: a `brand/` folder at the repo root (or the path the
user names), beside the design-system folder and never inside it, since the product serves its
assets from it. The design system's `sources` names `brand/tokens.css`, so the tokens have one
home.

## First pass

| File | Holds |
| :- | :- |
| `tokens.css` | The only source of the tokens, as custom properties: surfaces, text, accent (with hover, surface, border and on-accent), status, type (display, body and mono families, a scale), space, radius, focus ring, motion. One theme is the default; the other is a `[data-theme]` block. |
| `README.md` | The identity in one paragraph, a table of the files, how the wordmark is built, size rules, colour rules. |
| `wordmark-dark.svg`, `wordmark-light.svg`, `wordmark-mono.svg` | The name outlined to paths, so nothing depends on a font loading; mono uses `currentColor`. |
| `favicon.svg` | The small mark alone on a tile, one file for light and dark browser chrome. |
| `index.html` | The specimen: every asset at the sizes it is used, on both surfaces, the palette, the type scale, a few components. `noindex`, linked from nowhere. |

## Later, when a screen or a release needs it

App tiles, self-hosted fonts (WOFF2, each with its licence, and a `fonts.css`), and a script that
rebuilds the outlined assets from the font.

## Rules that make it hold

- One accent, for actions, links and the brand only; chrome stays neutral.
- Status colours mark live state, checks and alerts, never decoration.
- Categorical colours (charts, badges) avoid the status and accent hues and are always shown with
  their label.
- Body text meets WCAG AA on every surface; a form control's edge holds 3:1, decorative borders
  needn't.
- The README says which mark goes where: the full wordmark from a stated height up, the small
  mark below it and in every icon slot, never both in one lockup.

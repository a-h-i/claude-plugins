# Brand kit

What "Start one" writes for a new product: a `brand/` folder at the repo root (or the path the
user names), never inside the design-system folder, since the product serves its
assets from it. The design system's `sources` names `brand/tokens.css`, so the tokens have one
home.

## First pass

| File | Holds |
| :- | :- |
| `tokens.css` | The only source of the tokens, as custom properties: surfaces, text, accent (with hover, surface, border and on-accent), status, type (display, body and mono families, a scale), space, radius, focus ring, motion. One theme is the default; the other is a `[data-theme]` block. |
| `README.md` | The identity in one paragraph, a table of the files, what the logo is and how it is built, size rules, colour rules. |
| `logo-dark.svg`, `logo-light.svg`, `logo-mono.svg` | The logo, for dark and light surfaces; mono uses `currentColor`. Any text in it is outlined to paths, so nothing depends on a font loading. |
| `favicon.svg` | The logo's form for the smallest sizes, on a tile, one file for light and dark browser chrome. |
| `index.html` | The specimen: every asset at the sizes it is used, on both surfaces, the palette, the type scale, a few components. `noindex`, linked from nowhere. |

## The logo

A logo the user has is used as it is. Otherwise its kind follows the product and the direction:

- **Symbol:** a drawn mark on its own. Needs the name beside it until people know it.
- **Wordmark:** the name set in type. Suits a short, distinctive name.
- **Lettermark:** initials. Suits a long name.
- **Combination:** a symbol with the name, also used apart.

Say which kind and why. A kind that can't be read at 16px also needs a small form for the favicon.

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
- The README says which form of the logo goes where: the full one from a stated height up, the
  small one below it and in every icon slot.

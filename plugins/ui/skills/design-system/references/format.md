# Design system folder format

The folder (default `design-system/` at the repo root, or the path the repo or user names) is the
contract between `design-system`, which writes it, and `mockups`, which builds pages from it.

| File | Holds |
| :- | :- |
| `design-system.json` | The index: `name`, `prefix` (the class prefix, e.g. `ds`), `sources` (theme and style files read), `lastChange` |
| `tokens.json` | Color, spacing, radius, shadow, layout and type tokens, each with a `usage` note |
| `README.md` | A `## Brand` section first when the system was started from nothing (one line and a pointer to the brand kit, `references/brand-kit.md`), then the rules: layout patterns, when to use which component, a `## Screens` pointer, `## Known gaps` |
| `screens.md` | One entry per screen: name, route, where it sits, what it shows, its shot |
| `components/<Name>/README.md` | One component: when to use it, its variants, its rules |
| `components/<Name>/preview.html` | A live preview of the component using `bundle.css` |
| `components/bundle.css` | The `.<prefix>-*` classes the previews and mockups share, built only on token variables |
| `shots/` | Screenshots referenced from `screens.md`; no personal data |

`lastChange` is `{by: <git user.name>, at: <UTC ISO>, via: "Claude Code", note: <one line>}`.
Write `design-system.json` last, so a half-finished refresh never looks complete.

## tokens.json

```json
{
  "color":   {"tokens": [{"name": "brand", "value": "#2f6fed", "usage": "Primary actions and links."}]},
  "spacing": {"tokens": [{"name": "space-2", "value": "8px", "usage": "Gap between related controls."}]},
  "radius":  {"tokens": []},
  "shadow":  {"tokens": []},
  "layout":  {"tokens": []},
  "type": {
    "families": {"heading": "Inter, system-ui, sans-serif", "body": "Inter, system-ui, sans-serif"},
    "fontUrl": "https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap",
    "groups": [{"name": "body", "styles": [{"name": "body", "size": "14px", "weight": 400, "lineHeight": "20px", "usage": "Default text."}]}]
  }
}
```

- Every group is present, even when empty. `type.families.heading` and `.body` are required;
  `fontUrl` is optional (no link when absent).
- A token's `name` becomes the CSS variable `--<name>`; keep the code's own names so a mockup's
  variables read like the product's.
- `usage` says when to use the token, not what it looks like. A token nobody can describe is a
  Known gap, not a guess.

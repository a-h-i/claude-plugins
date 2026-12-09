#!/usr/bin/env bash
set -euo pipefail
mkdir -p src
cat > src/styles.css <<"CSS"
:root { --brand: #2f6fed; --surface: #ffffff; --text: #1a1a1a; }
.page { padding: 16px; font-family: system-ui; } .dialog { border-radius: 8px; padding: 16px; background: var(--surface); }
.btn { background: var(--brand); color: #fff; border-radius: 8px; padding: 8px 16px; }
CSS
cat > src/settings.html <<"HTML"
<!doctype html><title>Settings</title><link rel="stylesheet" href="styles.css">
<main class="page">
  <h1>Settings</h1>
  <button class="btn" data-open="profile-dialog">Edit profile</button>
  <dialog id="profile-dialog" class="dialog">
    <form method="dialog">
      <label>Display name <input name="name"></label>
      <label>Time zone <select name="tz"><option>UTC</option></select></label>
      <button class="btn">Save</button>
    </form>
  </dialog>
</main>
HTML
mkdir -p design-system/components
cat > design-system/design-system.json <<"FX"
{
  "name": "Example",
  "prefix": "ds",
  "sources": ["src/styles.css"],
  "lastChange": {"by": "example", "at": "2026-01-01T00:00:00Z", "via": "Claude Code", "note": "fixture"}
}
FX
cat > design-system/tokens.json <<"FX"
{
  "color": {"tokens": [{"name": "brand", "value": "#2f6fed", "usage": "Primary actions."},
                       {"name": "surface", "value": "#ffffff", "usage": "Page background."},
                       {"name": "text", "value": "#1a1a1a", "usage": "Body text."}]},
  "spacing": {"tokens": [{"name": "space-2", "value": "8px", "usage": "Gap between related controls."}]},
  "radius": {"tokens": [{"name": "radius-md", "value": "8px", "usage": "Cards and inputs."}]},
  "shadow": {"tokens": []},
  "layout": {"tokens": []},
  "type": {"families": {"heading": "system-ui, sans-serif", "body": "system-ui, sans-serif"},
           "groups": [{"name": "body", "styles": [{"name": "body", "size": "14px", "weight": 400, "lineHeight": "20px", "usage": "Default text."}]}]}
}
FX
cat > design-system/README.md <<"FX"
# Example design system

## Screens

See `screens.md`.

## Known gaps

- None.
FX
cat > design-system/components/bundle.css <<"FX"
.ds-button { background: var(--brand); color: var(--surface); border-radius: var(--radius-md); padding: var(--space-2); }
.ds-card { background: var(--surface); border-radius: var(--radius-md); }
FX

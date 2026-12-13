#!/usr/bin/env bash
set -euo pipefail
mkdir -p src prototype
cat > src/theme.css <<"CSS"
:root { --color-primary: #1d4ed8; --color-surface: #ffffff; --color-muted: #6b7280; --space-2: 8px; --space-4: 16px; --radius-md: 8px; }
.btn { background: var(--color-primary); color: #fff; border-radius: var(--radius-md); padding: var(--space-2) var(--space-4); }
.card { background: var(--color-surface); border-radius: var(--radius-md); padding: var(--space-4); }
CSS
cat > prototype/profile.html <<"HTML"
<!doctype html><title>Profile</title>
<div style="background:#ffffff;border-radius:8px;padding:16px">
  <h2 style="color:#111827">Jane Doe</h2>
  <p style="color:#6b7280">Member since 2024</p>
  <span style="background:#fef3c7;color:#92400e;border-radius:9999px;padding:2px 8px">Trial</span>
  <button style="background:#1d4ed8;color:#fff;border-radius:8px;padding:8px 16px">Edit</button>
</div>
HTML

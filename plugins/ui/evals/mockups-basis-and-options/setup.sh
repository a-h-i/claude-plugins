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
mkdir -p design-system
cp -r /home/ahi/repositories/claude-plugins/.claude/worktrees/ui/tests/ui/fixtures/ds-minimal/. design-system/

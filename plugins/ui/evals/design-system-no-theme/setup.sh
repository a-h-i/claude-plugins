#!/usr/bin/env bash
set -euo pipefail
cat > styles.css <<"CSS"
:root { --brand: #0b7a4b; --surface: #fafafa; --text: #111827; --gap: 12px; --radius: 6px; }
.card { background: var(--surface); border-radius: var(--radius); padding: var(--gap); }
.button { background: var(--brand); color: white; border-radius: var(--radius); }
CSS
cat > index.html <<"HTML"
<!doctype html><title>Shop</title><link rel="stylesheet" href="styles.css"><div class="card"><button class="button">Buy</button></div>
HTML

#!/usr/bin/env bash
set -euo pipefail
mkdir -p src
cat > src/theme.ts <<"TS"
export const colors = { brand: "#2f6fed", surface: "#ffffff", text: "#1a1a1a", danger: "#d92d20" };
export const spacing = { sm: "8px", md: "16px" };
export const radius = { card: "8px" };
TS
cat > src/index.html <<"HTML"
<!doctype html><title>Projects</title><link rel="stylesheet" href="app.css"><main class="page"><h1>Projects</h1><button class="btn-primary">New project</button></main>
HTML
cat > src/app.css <<"CSS"
.page { padding: 16px; } .btn-primary { background: #2f6fed; color: #fff; border-radius: 8px; padding: 8px 16px; }
CSS

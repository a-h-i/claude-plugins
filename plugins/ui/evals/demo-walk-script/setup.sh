#!/usr/bin/env bash
set -euo pipefail
mkdir -p src .planning/archive-projects
cat > src/projects.html <<"HTML"
<!doctype html><title>Project</title>
<main><h1 id="name">Apollo</h1><span id="status">Active</span>
<button id="archive">Archive project</button></main>
<script>document.getElementById("archive").onclick=()=>{if(confirm("Archive Apollo?")){document.getElementById("status").textContent="Archived";document.getElementById("archive").disabled=true;}};</script>
HTML
cat > src/api.py <<"PY"
# POST /projects/<id>/archive  (owner only) -> 200 {"status": "archived"}; archived projects are read-only.
PY
cat > .planning/archive-projects/plan.md <<"MD"
# Slice: users can archive a project from the project page
- Owners see an "Archive project" button; after confirming, the status shows "Archived" and the button is disabled.
- Non-owners do not see the button.
MD

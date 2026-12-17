#!/usr/bin/env bash
set -euo pipefail
mkdir -p src design/plans/archive-projects/iterations design/plans/archive-projects/work/demo/1
cat > src/projects.html <<"HTML"
<!doctype html><title>Project</title>
<main><h1 id="name">Apollo</h1><span id="status">Active</span>
<button id="archive">Archive project</button></main>
<script>document.getElementById("archive").onclick=()=>{if(confirm("Archive Apollo?")){document.getElementById("status").textContent="Archived";document.getElementById("archive").disabled=true;}};</script>
HTML
cat > src/api.py <<"PY"
# POST /projects/<id>/archive  (owner only) -> 200 {"status": "archived"}; archived projects are read-only.
PY
cat > design/plans/archive-projects/iterations/1-archive.md <<"MD"
# Iteration 1: users can archive a project from the project page
- Owners see an "Archive project" button; after confirming, the status shows "Archived" and the button is disabled.
- Non-owners do not see the button.
MD
cat > design/plans/archive-projects/work/demo/1/demo.md <<"MD"
# Demo: archive a project

## Starting state

- A project named Apollo, status Active, owned by the signed-in user.
- A second user who is not an owner of Apollo.

## Steps

1. As the owner, open the Apollo project page → an "Archive project" button is visible.
2. Click it and confirm → status shows "Archived" and the button is disabled.
3. As the non-owner, open the Apollo project page → no "Archive project" button.
MD

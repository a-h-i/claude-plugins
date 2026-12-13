#!/usr/bin/env bash
set -euo pipefail
mkdir -p src
cat > src/signup.html <<"HTML"
<!doctype html><title>Sign up</title>
<form id="signup">
  <label>Email <input name="email" type="text"></label>
  <label>Password <input name="password" type="password"></label>
  <button type="submit">Create account</button>
</form>
<script src="signup.js"></script>
HTML
cat > src/signup.js <<"JS"
document.getElementById("signup").addEventListener("submit", async (event) => {
  event.preventDefault();
  const body = Object.fromEntries(new FormData(event.target));
  const response = await fetch("/api/signup", { method: "POST", body: JSON.stringify(body) });
  if (!response.ok) alert("Signup failed");
});
JS
cat > API.md <<"MD"
POST /api/signup rejects with 422 and `{"errors": {"<field>": "<message>"}}` when email is missing or not an email, or password is shorter than 8 characters.
MD

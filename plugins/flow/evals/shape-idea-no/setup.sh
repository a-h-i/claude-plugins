#!/usr/bin/env bash
set -euo pipefail
mkdir -p ops
cat > README.md <<"MD"
# side projects

Three small apps on one machine: `recipes`, `bookmarks` and `family-calendar`. Only `family-calendar` is used by anyone but me.
MD
cat > ops/check.sh <<"SH"
#!/usr/bin/env bash
# Cron, every 5 minutes. Mails me when an app does not answer.
for app in recipes bookmarks; do
  curl -fsS "https://$app.example.org/health" >/dev/null || echo "$app is down" | mail -s "$app down" me@example.org
done
SH
mkdir -p design/plans/status-page && printf "# status-page\n\nGoal: see at a glance which side projects are up. Phase: talking it through.\n" > design/plans/status-page/README.md

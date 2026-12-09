#!/usr/bin/env bash
# Breaks a copy of the marketplace one way at a time and checks validate.sh catches each.
set -uo pipefail
repo="$(cd "$(dirname "$0")/.." && pwd)"
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT
failures=0

# A fake plugin cache: another marketplace with a skill `clashy` and an agent `clashy-agent`, and
# ahi's own cache entry holding our real names, which must not count as clashes.
cache="$work/cache"
mkdir -p "$cache/other/plug/1.0.0/skills/clashy" "$cache/other/plug/1.0.0/agents" \
  "$cache/ahi/groundwork/0.1.0/skills/principles" "$cache/ahi/groundwork/0.1.0/agents"
printf -- "---\nname: clashy\n---\n" > "$cache/other/plug/1.0.0/skills/clashy/SKILL.md"
printf -- "---\nname: clashy-agent\n---\n" > "$cache/other/plug/1.0.0/agents/clashy-agent.md"
printf -- "---\nname: aposd-engineer\n---\n" > "$cache/ahi/groundwork/0.1.0/agents/aposd-engineer.md"
# Fake user skills: one of the user's own and one synced from a claude.ai account.
users="$work/userskills"
mkdir -p "$users/userclash" "$users/synced/acct/syncclash"
export DENIED="forbidden""term"
echo "$DENIED" > "$work/denylist.txt"

skill() { # skill <plugin dir> <name> [body]
  mkdir -p "$1/skills/$2"
  printf -- '---\nname: %s\ndescription: Use when testing the validator.\n---\n\n%s\n' "$2" "${3:-Body.}" > "$1/skills/$2/SKILL.md"
}

# Copies the repo into a fresh git repo, with a router and an agent so every check has a target.
fresh() {
  local d="$work/copy"
  rm -rf "$d" && mkdir -p "$d"
  (cd "$repo" && git ls-files -co --exclude-standard | grep -v '^\.superpowers/' | tar -cf - -T -) | tar -xf - -C "$d"
  local g="$d/plugins/groundwork"
  [ -d "$g/skills/stub-skill" ] || [ -n "$(ls "$g/skills" 2>/dev/null)" ] || skill "$g" stub-skill
  [ -d "$g/skills/groundwork-router" ] || skill "$g" groundwork-router "$(ls "$g/skills" | sed 's/^/groundwork:/' | tr '\n' ' ')"
  if [ -z "$(ls "$g/agents" 2>/dev/null)" ]; then
    mkdir -p "$g/agents"
    printf -- '---\nname: stub-agent\ndescription: Use when testing the validator.\n---\n\nBody.\n' > "$g/agents/stub-agent.md"
    echo "groundwork:stub-agent" >> "$g/skills/groundwork-router/SKILL.md"
  fi
  (cd "$d" && git init -q && git add -A)
  echo "$d"
}

run() { (cd "$1" && AHI_PLUGIN_CACHE="$cache" AHI_USER_SKILLS="$users" AHI_DENYLIST="$work/denylist.txt" bash scripts/validate.sh) 2>&1; }

expect_error() { # expect_error <label> <expected substring> <breakage command, run in the copy>
  local d out code
  d="$(fresh)"
  (cd "$d" && eval "$3" && git add -A)
  out="$(run "$d")"; code=$?
  if [ $code -ne 0 ] && grep -qF -- "$2" <<<"$out"; then
    echo "ok   $1"
  else
    echo "FAIL $1: exit $code, expected '$2' in:"; sed 's/^/     /' <<<"$out"; failures=$((failures + 1))
  fi
}

expect_pass() { # expect_pass <label> <change command, run in the copy>
  local d out code
  d="$(fresh)"
  (cd "$d" && eval "$2" && git add -A)
  out="$(run "$d")"; code=$?
  if [ $code -eq 0 ]; then echo "ok   $1"; else echo "FAIL $1: exit $code:"; sed 's/^/     /' <<<"$out"; failures=$((failures + 1)); fi
}

d="$(fresh)"; out="$(run "$d")"
if [ $? -eq 0 ]; then echo "ok   clean copy passes"; else echo "FAIL clean copy:"; sed 's/^/     /' <<<"$out"; failures=$((failures + 1)); fi

d="$(fresh)"; out="$( (cd "$d" && AHI_PLUGIN_CACHE="$cache" AHI_USER_SKILLS="$work/no-such-dir" AHI_DENYLIST="$work/denylist.txt" bash scripts/validate.sh) 2>&1)"
if [ $? -eq 0 ]; then echo "ok   passes without user skills"; else echo "FAIL passes without user skills:"; sed 's/^/     /' <<<"$out"; failures=$((failures + 1)); fi

G=plugins/groundwork
expect_error "name mismatch" "does not match directory name" "mkdir -p $G/skills/wrong && printf -- '---\nname: right\ndescription: Use when x.\n---\nx\n' > $G/skills/wrong/SKILL.md"
expect_error "installed clash" "clashes with installed" "mkdir -p $G/skills/clashy && printf -- '---\nname: clashy\ndescription: Use when x.\n---\nx\n' > $G/skills/clashy/SKILL.md && echo groundwork:clashy >> $G/skills/groundwork-router/SKILL.md"
expect_error "installed agent clash" "clashes with installed" "printf -- '---\nname: clashy-agent\ndescription: Use when x.\n---\nx\n' > $G/agents/clashy-agent.md && echo groundwork:clashy-agent >> $G/skills/groundwork-router/SKILL.md"
expect_error "user skill clash" "clashes with installed" "mkdir -p $G/skills/userclash && printf -- '---\nname: userclash\ndescription: Use when x.\n---\nx\n' > $G/skills/userclash/SKILL.md && echo groundwork:userclash >> $G/skills/groundwork-router/SKILL.md"
expect_error "synced skill clash" "clashes with installed" "mkdir -p $G/skills/syncclash && printf -- '---\nname: syncclash\ndescription: Use when x.\n---\nx\n' > $G/skills/syncclash/SKILL.md && echo groundwork:syncclash >> $G/skills/groundwork-router/SKILL.md"
expect_error "denylisted term" "denylisted term" "echo \"Made at \$DENIED.\" >> README.md"
expect_error "router misses a skill" "groundwork-router does not mention" "sed -i 's/groundwork:[a-z-]*//g' $G/skills/groundwork-router/SKILL.md"
expect_error "agent preloads missing skill" "preloads skill" "a=\$(ls $G/agents/*.md | head -1) && sed -i '0,/^description:/s//skills: [no-such-skill]\ndescription:/' \"\$a\""
expect_pass "dependency without a router" "python3 -c \"import json,sys; p=sys.argv[1]; j=json.load(open(p)); j['dependencies']=[sys.argv[2]]; json.dump(j,open(p,'w'))\" plugins/groundwork/.claude-plugin/plugin.json ui && echo 'See ui:mockups.' >> $G/skills/principles/SKILL.md"
expect_pass "direct reference past a router" "python3 -c \"import json,sys; p=sys.argv[1]; j=json.load(open(p)); j['dependencies']=[sys.argv[2]]; json.dump(j,open(p,'w'))\" plugins/ui/.claude-plugin/plugin.json groundwork && echo 'See groundwork:principles.' >> plugins/ui/skills/mockups/SKILL.md"
expect_error "reference to a missing dependency skill" "does not exist in ui" "python3 -c \"import json,sys; p=sys.argv[1]; j=json.load(open(p)); j['dependencies']=[sys.argv[2]]; json.dump(j,open(p,'w'))\" plugins/groundwork/.claude-plugin/plugin.json ui && echo 'See ui:no-such-skill.' >> $G/skills/principles/SKILL.md"
expect_error "unlisted plugin dir" "marketplace.json plugins and plugins/ directories differ" "mkdir -p plugins/extra/.claude-plugin && echo '{\"name\":\"extra\"}' > plugins/extra/.claude-plugin/plugin.json"

[ $failures -eq 0 ] && echo "PASS: all validator checks" || { echo "$failures check(s) failed"; exit 1; }

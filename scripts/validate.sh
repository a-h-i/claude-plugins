#!/usr/bin/env bash
# Validates the marketplace the way Claude Code will read it, plus this repo's naming and content rules.
set -euo pipefail
shopt -s nullglob
cd "$(dirname "$0")/.."

fail=0
err() { echo "ERROR: $*" >&2; fail=1; }

command -v claude >/dev/null || { echo "claude CLI not found" >&2; exit 2; }

claude plugin validate --strict . || fail=1
for p in plugins/*/; do
  claude plugin validate --strict "$p" || fail=1
done

# Every relative-path plugin in marketplace.json must exist, and every plugin directory must be listed.
listed=$(python3 -I -c 'import json;[print(p["source"].removeprefix("./")) for p in json.load(open(".claude-plugin/marketplace.json"))["plugins"] if isinstance(p["source"], str)]' | sort)
present=$(ls -d plugins/*/ | sed 's:/$::' | sort)
[ "$listed" = "$present" ] || { err "marketplace.json plugins and plugins/ directories differ:"; diff <(echo "$listed") <(echo "$present") >&2 || true; }

# Skill directory names must match their frontmatter name and be unique across the marketplace.
all=""
for sk in plugins/*/skills/*/; do
  n=$(basename "$sk")
  [ -f "$sk/SKILL.md" ] || { err "$sk has no SKILL.md"; continue; }
  fm=$(awk 'NR>1 && /^---/{exit} /^name:/{sub(/^name:[ ]*/,""); print; exit}' "$sk/SKILL.md")
  [ "$fm" = "$n" ] || err "$sk frontmatter name '$fm' does not match directory name"
  all="$all$n"$'\n'
done
dups=$(printf '%s' "$all" | sort | uniq -d)
[ -z "$dups" ] || err "skill names duplicated across plugins: $dups"

# Skill and agent names must not clash with the user's own skills or another installed marketplace:
# harness-sync keeps the first skill per name, and loads user and synced skills before plugins.
cache="${AHI_PLUGIN_CACHE:-$HOME/.claude/plugins/cache}"
users="${AHI_USER_SKILLS:-$HOME/.claude/skills}"
mp_name=$(python3 -I -c 'import json;print(json.load(open(".claude-plugin/marketplace.json"))["name"])')
if [ -d "$cache" ]; then
  installed=$( { find "$cache" -mindepth 5 -maxdepth 5 -path '*/skills/*' -type d -not -path "$cache/$mp_name/*" -printf '%f\n'
                 find "$cache" -mindepth 5 -maxdepth 5 -path '*/agents/*.md' -not -path "$cache/$mp_name/*" -printf '%f\n' | sed 's/\.md$//'
                 [ -d "$users" ] && find "$users" -mindepth 1 -maxdepth 1 -type d -not -name synced -printf '%f\n'
                 [ -d "$users/synced" ] && find "$users/synced" -mindepth 2 -maxdepth 2 -type d -printf '%f\n'; true; } | sort -u)
  ours=$( { ls plugins/*/skills 2>/dev/null; ls plugins/*/agents 2>/dev/null | sed -n 's/\.md$//p'; } | grep -v ':$' | grep -v '^$' | sort -u)
  for n in $(comm -12 <(echo "$ours") <(echo "$installed")); do err "name $n clashes with installed plugin skill or agent $n"; done
else
  echo "NOTE: no plugin cache at $cache; installed-name clash check skipped"
fi

# No denylisted term (employer, client, personal ids) in any tracked or new file.
deny="${AHI_DENYLIST:-$(cd "$(git rev-parse --git-common-dir)/.." && pwd)/.planning/denylist.txt}"
if [ -f "$deny" ]; then
  while IFS= read -r term; do
    [ -z "$term" ] && continue
    hits=$(git ls-files -co --exclude-standard -z | grep -zv '^\.planning/' | xargs -0 -r grep -liF -- "$term" 2>/dev/null || true)
    [ -z "$hits" ] || err "denylisted term in: $(echo $hits)"
  done < "$deny"
else
  echo "NOTE: no denylist at $deny; denylist scan skipped"
fi

# Dependencies must resolve and be acyclic; references must follow them.
python3 -I - . <<'PY' || fail=1
import json, os, re, sys

root = sys.argv[1]
errors = []
def err(msg): errors.append(msg)

mp = json.load(open(f"{root}/.claude-plugin/marketplace.json"))
mp_name = mp.get("name")
plugins = [p["name"] for p in mp["plugins"]]
cross_ok = set(mp.get("allowCrossMarketplaceDependenciesOn", []))

internal, external = {}, {}
for p in plugins:
    pj = f"{root}/plugins/{p}/.claude-plugin/plugin.json"
    internal[p], external[p] = [], set()
    deps = json.load(open(pj)).get("dependencies", []) if os.path.exists(pj) else []
    for d in deps:
        name, mkt = (d.get("name"), d.get("marketplace")) if isinstance(d, dict) else (d.split("@", 1) + [None])[:2]
        if mkt is None or mkt == mp_name:
            if name == p: err(f"plugin {p} depends on itself")
            elif name not in plugins: err(f"plugin {p} depends on unknown plugin {name}")
            else: internal[p].append(name)
        elif mkt not in cross_ok: err(f"plugin {p} depends on {name}@{mkt}, but {mkt} is not in allowCrossMarketplaceDependenciesOn")
        else: external[p].add(name)

state = {}
def visit(p, path):
    if state.get(p) == 2: return
    if state.get(p) == 1:
        err("dependency cycle: " + " -> ".join(path[path.index(p):])); return
    state[p] = 1
    for q in internal[p]: visit(q, path + [q])
    state[p] = 2
for p in plugins: visit(p, [p])

def meta_name(src):
    m = re.search(r"export\s+const\s+meta\s*=\s*\{[^}]*?\bname\s*:\s*['\"]([^'\"]+)", src, re.S)
    return m.group(1) if m else None

def provided(p):
    base = f"{root}/plugins/{p}"
    ls = lambda sub: sorted(os.listdir(f"{base}/{sub}")) if os.path.isdir(f"{base}/{sub}") else []
    skills = {n for n in ls("skills") if os.path.isdir(f"{base}/skills/{n}")}
    agents = {n[:-3] for n in ls("agents") if n.endswith(".md")}
    wfs = {meta_name(open(f"{base}/workflows/{f}").read()) or f[:-3] for f in ls("workflows") if f.endswith(".js")}
    return skills, agents, wfs
prov = {p: provided(p) for p in plugins}
router = {p: f"{p}-router" in prov[p][0] for p in plugins}

# prefix:name tokens that name a known plugin must follow the dependencies and exist.
known = set(plugins) | set().union(*external.values())
token = re.compile(r"(?<![\w/.-])/?([a-z][a-z0-9-]*):([a-z][a-z0-9-]+)")
exts = (".md", ".js", ".json", ".py", ".html", ".sh", ".yaml", ".yml")
for p in plugins:
    skip = f"{root}/plugins/{p}/.claude-plugin/plugin.json"
    for dp, dns, fns in os.walk(f"{root}/plugins/{p}"):
        dns[:] = [d for d in dns if not d.startswith(".git") and d not in ("node_modules", "results")]
        for fn in sorted(fns):
            path = os.path.join(dp, fn)
            if not fn.endswith(exts) or path == skip: continue
            for ln, line in enumerate(open(path, errors="replace"), 1):
                for q, n in token.findall(line):
                    if q not in known: continue
                    where = f"{os.path.relpath(path, root)}:{ln}"
                    if q == p:
                        if not any(n in s for s in prov[p]): err(f"{where}: {q}:{n} does not exist in {p}")
                    elif q not in internal[p] and q not in external[p]:
                        err(f"{where}: {p} references {q}:{n} but does not depend on {q}")
                    elif q in internal[p]:
                        if not any(n in s for s in prov[q]): err(f"{where}: {q}:{n} does not exist in {q}")

# Bare names in an agent's `skills:` preload are skills of the agent's own plugin.
for p in plugins:
    adir = f"{root}/plugins/{p}/agents"
    for fn in sorted(os.listdir(adir)) if os.path.isdir(adir) else []:
        if not fn.endswith(".md"): continue
        fm = re.match(r"---\n(.*?)\n---", open(f"{adir}/{fn}").read(), re.S)
        m = re.search(r"^skills:[ \t]*(\[.*?\]|(?:\n[ \t]*-.*)+)", fm.group(1), re.M) if fm else None
        if not m: continue
        block = m.group(1)
        names = re.findall(r"[\w:.-]+", block) if block.startswith("[") else re.findall(r"^[ \t]*-[ \t]*['\"]?([\w:.-]+)", block, re.M)
        for s in names:
            if ":" not in s and s not in prov[p][0]:
                err(f"plugins/{p}/agents/{fn}: preloads skill {s}, which is not a skill of {p}")

# A router names every other skill and agent of its plugin as plugin:name.
for p in plugins:
    if not router[p]: continue
    text = open(f"{root}/plugins/{p}/skills/{p}-router/SKILL.md").read()
    missing = sorted(n for n in (prov[p][0] | prov[p][1]) - {f"{p}-router"} if not re.search(rf"(?<![\w-]){p}:{re.escape(n)}(?![\w-])", text))
    if missing: err(f"{p}-router does not mention: {', '.join(missing)}")

for e in errors: print(f"ERROR: {e}", file=sys.stderr)
sys.exit(1 if errors else 0)
PY

# Frontmatter must be strict YAML: other harnesses refuse a skill Claude Code accepts.
python3 - <<'PY' || fail=1
import glob, re, sys, yaml
bad = 0
for path in sorted(glob.glob("plugins/*/skills/*/SKILL.md") + glob.glob("plugins/*/agents/*.md")):
    m = re.match(r"---\n(.*?)\n---\n", open(path).read(), re.S)
    try:
        yaml.safe_load(m.group(1)) if m else None
    except yaml.YAMLError as e:
        print(f"ERROR: {path} frontmatter is not valid YAML: {str(e).splitlines()[0]}"); bad = 1
sys.exit(bad)
PY

[ -z "$(find plugins -type l)" ] || err "symlinks are not allowed; vendor the files"

[ $fail -eq 0 ] && echo "OK: marketplace is valid" || exit 1

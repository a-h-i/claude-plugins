#!/usr/bin/env bash
# Runs `claude plugin eval` on a copy of plugins/<name> with its dependencies' skills, agents and workflows merged in.
# `claude plugin eval` does not load a plugin that declares dependencies, so the copy declares none.
# Dependencies' hooks are not merged, so a dependency that injects context through a hook behaves differently here.
# Usage: scripts/eval.sh <plugin> [claude plugin eval options...]
set -euo pipefail
[ $# -ge 1 ] || { echo "usage: scripts/eval.sh <plugin> [claude plugin eval options...]" >&2; exit 2; }
name="$1"; shift
root="$(cd "$(dirname "$0")/.." && pwd)"
src="$root/plugins/$name"
[ -d "$src" ] || { echo "no plugin at $src" >&2; exit 1; }
tmp="$(mktemp -d)"; trap 'rm -rf "$tmp"' EXIT
cp -r "$src" "$tmp/$name"
rm -rf "$tmp/$name/evals/results"

python3 - "$tmp/$name" "$root" "${AHI_PLUGIN_CACHE:-$HOME/.claude/plugins/cache}" "${AHI_INSTALLED:-$HOME/.claude/plugins/installed_plugins.json}" <<'PY'
import json, os, re, shutil, sys
dest, root, cache, installed_file = sys.argv[1:5]
mp = json.load(open(f"{root}/.claude-plugin/marketplace.json"))["name"]
manifest = f"{dest}/.claude-plugin/plugin.json"
plugin = json.load(open(manifest))
installed = json.load(open(installed_file)).get("plugins", {}) if os.path.exists(installed_file) else {}

def locate(dep, parent_mkt):
    name, mkt = (dep.get("name"), dep.get("marketplace")) if isinstance(dep, dict) else (dep.split("@", 1) + [None])[:2]
    mkt = mkt or parent_mkt
    if mkt == mp:
        return name, mkt, f"{root}/plugins/{name}"
    entries = installed.get(f"{name}@{mkt}", [])
    user = [e for e in entries if e.get("scope") == "user"] or entries
    if user and os.path.isdir(user[0].get("installPath", "")):
        return name, mkt, user[0]["installPath"]
    versions = f"{cache}/{mkt}/{name}"
    if not os.path.isdir(versions) or not os.listdir(versions):
        sys.exit(f"dependency {name}@{mkt} is not installed (looked in {installed_file} and {versions})")
    return name, mkt, os.path.join(versions, max(os.listdir(versions), key=lambda v: os.path.getmtime(os.path.join(versions, v))))

seen, deps, queue = set(), set(), [(d, mp) for d in plugin.pop("dependencies", [])]
while queue:
    dep, parent_mkt = queue.pop()
    name, mkt, path = locate(dep, parent_mkt)
    if path in seen: continue
    if not os.path.isdir(path): sys.exit(f"dependency {name}@{mkt} not found at {path}")
    seen.add(path); deps.add(name)
    dep_manifest = f"{path}/.claude-plugin/plugin.json"
    queue += [(d, mkt) for d in (json.load(open(dep_manifest)).get("dependencies", []) if os.path.exists(dep_manifest) else [])]
    for kind in ("skills", "agents", "workflows"):
        if not os.path.isdir(f"{path}/{kind}"): continue
        os.makedirs(f"{dest}/{kind}", exist_ok=True)
        for entry in os.listdir(f"{path}/{kind}"):
            target = f"{dest}/{kind}/{entry}"
            if os.path.exists(target): sys.exit(f"{kind}/{entry} from {path} clashes with one already in the copy")
            (shutil.copytree if os.path.isdir(f"{path}/{kind}/{entry}") else shutil.copy2)(f"{path}/{kind}/{entry}", target)
json.dump(plugin, open(manifest, "w"), indent=2)

# In the copy every merged skill and agent is <plugin>:<name>, so references to a dependency's prefix follow it.
prefix = re.compile(r"(?<![\w/.-])(" + "|".join(map(re.escape, sorted(deps))) + r"):(?=[a-z])") if deps else None
for dp, _, fns in os.walk(dest) if prefix else []:
    for fn in fns:
        if not fn.endswith((".md", ".js")) or "/evals" in dp: continue
        f = os.path.join(dp, fn)
        text = open(f, errors="replace").read()
        new = prefix.sub(f"{plugin['name']}:", text)
        if new != text: open(f, "w").write(new)
PY

args=("$@")
has_out=0
for a in "${args[@]}"; do [[ "$a" == --output-dir || "$a" == --output-dir=* ]] && has_out=1; done
[ $has_out -eq 1 ] || args+=(--output-dir "$src/evals/results/$(date -u +%Y-%m-%dT%H-%M-%SZ)")
claude plugin eval "$tmp/$name" "${args[@]}"

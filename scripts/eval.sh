#!/usr/bin/env bash
# Runs `claude plugin eval` on a copy of plugins/<name> with its dependencies' skills, agents and workflows merged in.
# `claude plugin eval` does not load a plugin that declares dependencies, so the copy declares none.
# Usage: scripts/eval.sh <plugin> [claude plugin eval options...]
set -euo pipefail
name="$1"; shift
root="$(cd "$(dirname "$0")/.." && pwd)"
src="$root/plugins/$name"
[ -d "$src" ] || { echo "no plugin at $src" >&2; exit 1; }
tmp="$(mktemp -d)"; trap 'rm -rf "$tmp"' EXIT
cp -r "$src" "$tmp/$name"
rm -rf "$tmp/$name/evals/results"

python3 - "$tmp/$name" "$root" "${AHI_PLUGIN_CACHE:-$HOME/.claude/plugins/cache}" <<'PY'
import json, os, re, shutil, sys
dest, root, cache = sys.argv[1:4]
mp = json.load(open(f"{root}/.claude-plugin/marketplace.json"))["name"]
manifest = f"{dest}/.claude-plugin/plugin.json"
plugin = json.load(open(manifest))

def locate(dep):
    name, mkt = (dep.get("name"), dep.get("marketplace")) if isinstance(dep, dict) else (dep.split("@", 1) + [None])[:2]
    if mkt in (None, mp):
        return f"{root}/plugins/{name}"
    versions = f"{cache}/{mkt}/{name}"
    if not os.path.isdir(versions) or not os.listdir(versions):
        sys.exit(f"dependency {name}@{mkt} is not installed (looked in {versions})")
    return os.path.join(versions, max(os.listdir(versions), key=lambda v: os.path.getmtime(os.path.join(versions, v))))

seen, queue = set(), list(plugin.pop("dependencies", []))
while queue:
    path = locate(queue.pop())
    if path in seen: continue
    seen.add(path)
    dep_manifest = f"{path}/.claude-plugin/plugin.json"
    queue += json.load(open(dep_manifest)).get("dependencies", []) if os.path.exists(dep_manifest) else []
    for kind in ("skills", "agents", "workflows"):
        if not os.path.isdir(f"{path}/{kind}"): continue
        os.makedirs(f"{dest}/{kind}", exist_ok=True)
        for entry in os.listdir(f"{path}/{kind}"):
            target = f"{dest}/{kind}/{entry}"
            if os.path.exists(target): sys.exit(f"{kind}/{entry} from {path} clashes with one already in the copy")
            (shutil.copytree if os.path.isdir(f"{path}/{kind}/{entry}") else shutil.copy2)(f"{path}/{kind}/{entry}", target)
json.dump(plugin, open(manifest, "w"), indent=2)

# In the copy every merged skill and agent is <plugin>:<name>, so references to a dependency's prefix follow it.
deps = {os.path.basename(os.path.dirname(p)) if os.path.dirname(p).startswith(cache) else os.path.basename(p) for p in seen}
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
[[ " ${args[*]-} " == *" --output-dir "* ]] || args+=(--output-dir "$src/evals/results/$(date -u +%Y-%m-%dT%H-%M-%SZ)")
claude plugin eval "$tmp/$name" "${args[@]}"

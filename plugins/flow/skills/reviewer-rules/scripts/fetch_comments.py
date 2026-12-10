#!/usr/bin/env python3
"""Export every comment one reviewer left on a GitHub repository's pull requests, as JSON lines, oldest first."""
import argparse
import json
import subprocess
import sys


def gh(*args):
    out = subprocess.run(["gh", "api", *args], capture_output=True, text=True)
    if out.returncode != 0:
        sys.exit(f"gh api {' '.join(args)} failed: {out.stderr.strip()}")
    return out.stdout


def pages(path, *extra):
    """Items of a paginated list endpoint; `--slurp` wraps each page in one outer array."""
    return [item for page in json.loads(gh("--paginate", "--slurp", path, *extra)) for item in page]


def search_prs(repo, login, since):
    found = {}
    for qualifier in ("reviewed-by", "commenter"):
        q = f"repo:{repo} is:pr {qualifier}:{login}" + (f" updated:>={since}" if since else "")
        for page in json.loads(gh("--paginate", "--slurp", "-X", "GET", "search/issues", "-f", f"q={q}", "-f", "per_page=100")):
            for item in page["items"]:
                found[item["number"]] = item["title"]
    return found


def row(pr, title, kind, created_at, body, path=None, line=None, diff_hunk=None):
    return {"pr": pr, "pr_title": title, "created_at": created_at, "kind": kind,
            "path": path, "line": line, "diff_hunk": diff_hunk, "body": body}


def comments_on(repo, pr, title, login):
    by = lambda c: (c.get("user") or {}).get("login") == login
    rows = [row(pr, title, "inline", c["created_at"], c["body"], c.get("path"),
                c.get("line") or c.get("original_line"), c.get("diff_hunk"))
            for c in pages(f"repos/{repo}/pulls/{pr}/comments?per_page=100") if by(c)]
    rows += [row(pr, title, "review", r["submitted_at"], r["body"])
             for r in pages(f"repos/{repo}/pulls/{pr}/reviews?per_page=100") if by(r) and r.get("body") and r.get("submitted_at")]
    rows += [row(pr, title, "conversation", c["created_at"], c["body"])
             for c in pages(f"repos/{repo}/issues/{pr}/comments?per_page=100") if by(c)]
    return rows


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("repo", help="owner/name")
    p.add_argument("login", help="the reviewer's GitHub login")
    p.add_argument("--since", help="only pull requests updated on or after this date (YYYY-MM-DD)")
    args = p.parse_args()
    rows = [r for pr, title in sorted(search_prs(args.repo, args.login, args.since).items())
            for r in comments_on(args.repo, pr, title, args.login)]
    for r in sorted(rows, key=lambda r: r["created_at"]):
        print(json.dumps(r, ensure_ascii=False))
    print(f"{len(rows)} comments on {len({r['pr'] for r in rows})} pull requests", file=sys.stderr)


if __name__ == "__main__":
    main()

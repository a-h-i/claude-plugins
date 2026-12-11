"""Tests for the reviewer comment export."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[2] / "plugins/flow/skills/reviewer-rules/scripts/fetch_comments.py"

ME = {"login": "rev"}
OTHER = {"login": "someone"}
RESPONSES = {
    "search/issues": [{"items": [{"number": 7, "title": "Add refunds"}]}, {"items": [{"number": 3, "title": "Fix tax"}]}],
    "repos/o/r/pulls/7/comments?per_page=100": [[
        {"user": ME, "created_at": "2026-02-01T10:00:00Z", "body": "float here?", "path": "a.py", "line": None,
         "original_line": 12, "diff_hunk": "@@ -1 +1 @@"},
        {"user": OTHER, "created_at": "2026-02-01T11:00:00Z", "body": "not mine", "path": "a.py", "line": 3, "diff_hunk": ""},
    ]],
    "repos/o/r/pulls/7/reviews?per_page=100": [[
        {"user": ME, "submitted_at": "2026-02-01T12:00:00Z", "body": "Needs a taxed test."},
        {"user": ME, "submitted_at": "2026-02-01T12:30:00Z", "body": ""},
        {"user": ME, "submitted_at": None, "body": "pending draft"},
    ]],
    "repos/o/r/issues/7/comments?per_page=100": [[]],
    "repos/o/r/pulls/3/comments?per_page=100": [[]],
    "repos/o/r/pulls/3/reviews?per_page=100": [[]],
    "repos/o/r/issues/3/comments?per_page=100": [[{"user": ME, "created_at": "2026-01-05T09:00:00Z", "body": "LGTM"}]],
}

FAKE_GH = """#!{python}
import json, sys
responses = json.load(open({responses!r}))
args = sys.argv[1:]
with open({log!r}, "a") as log:
    log.write(json.dumps(args) + "\\n")
path = next(a for a in args[1:] if "/" in a and not a.startswith(("-", "q=")))
if path not in responses:
    sys.stderr.write("unknown " + path)
    sys.exit(1)
body = responses[path]
if path == "search/issues":
    q = next(a for a in args if a.startswith("q="))
    body = [body[0]] if "reviewed-by" in q else [body[1]]
print(json.dumps(body))
"""


class FetchCommentsTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp)
        (self.tmp / "responses.json").write_text(json.dumps(RESPONSES))
        self.log = self.tmp / "calls.log"
        gh = self.tmp / "gh"
        gh.write_text(FAKE_GH.format(python=sys.executable, responses=str(self.tmp / "responses.json"), log=str(self.log)))
        gh.chmod(0o755)

    def run_script(self, *args):
        env = {**os.environ, "PATH": f"{self.tmp}{os.pathsep}{os.environ['PATH']}"}
        return subprocess.run([sys.executable, "-I", str(SCRIPT), *args], capture_output=True, text=True, env=env)

    def test_exports_only_the_reviewers_comments_oldest_first(self):
        out = self.run_script("o/r", "rev")
        self.assertEqual(out.returncode, 0, out.stderr)
        rows = [json.loads(line) for line in out.stdout.splitlines()]
        self.assertEqual([(r["pr"], r["kind"], r["body"]) for r in rows], [
            (3, "conversation", "LGTM"),
            (7, "inline", "float here?"),
            (7, "review", "Needs a taxed test."),
        ])
        self.assertEqual(rows[1]["line"], 12)
        self.assertEqual(rows[1]["pr_title"], "Add refunds")
        self.assertIn("3 comments on 2 pull requests", out.stderr)

    def test_since_narrows_the_search(self):
        self.run_script("o/r", "rev", "--since", "2026-01-01")
        queries = [a for line in self.log.read_text().splitlines() for a in json.loads(line) if a.startswith("q=")]
        self.assertTrue(queries)
        self.assertTrue(all("updated:>=2026-01-01" in q for q in queries))

    def test_a_failing_gh_call_stops_with_its_error(self):
        out = self.run_script("x/y", "rev")
        self.assertNotEqual(out.returncode, 0)
        self.assertIn("failed", out.stderr)


if __name__ == "__main__":
    unittest.main()

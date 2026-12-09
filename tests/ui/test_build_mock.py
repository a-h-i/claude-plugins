"""Tests for the mockup page builder."""
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "plugins/ui/skills/mockups/scripts/build_mock.py"
FIXTURE = Path(__file__).parent / "fixtures/ds-minimal"


class BuildMockTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp)
        self.ds = self.tmp / "design-system"
        shutil.copytree(FIXTURE, self.ds)
        self.out = self.tmp / "out"

    def body(self, html, name="page.html"):
        path = self.tmp / name
        path.write_text("Settings\n" + html)
        return path

    def build(self, *bodies):
        return subprocess.run([sys.executable, "-I", str(SCRIPT), str(self.ds), str(self.out), *map(str, bodies)],
                              capture_output=True, text=True)

    def edit_tokens(self, change):
        path = self.ds / "tokens.json"
        tokens = json.loads(path.read_text())
        change(tokens)
        path.write_text(json.dumps(tokens))

    def test_builds_page_with_token_variables(self):
        result = self.build(self.body('<div class="ds-card" style="color: var(--brand)">Hi</div>'))
        self.assertEqual(result.returncode, 0, result.stderr)
        page = (self.out / "page.html").read_text()
        self.assertIn("--brand: #2f6fed", page)
        self.assertIn("<title>Settings</title>", page)
        self.assertIn('class="ds-card"', page)

    def test_reports_undefined_variable(self):
        result = self.build(self.body('<p style="color: var(--nope)">x</p>'))
        self.assertEqual(result.returncode, 1)
        self.assertIn("undefined variables: nope", result.stderr)

    def test_reports_unknown_prefixed_class(self):
        result = self.build(self.body('<p class="ds-ghost">x</p>'))
        self.assertEqual(result.returncode, 1)
        self.assertIn("ds-ghost", result.stderr)

    def test_class_defined_in_page_style_is_known(self):
        result = self.build(self.body('<style>.ds-local { color: var(--text); }</style><p class="ds-local">x</p>'))
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_expands_icon_and_rejects_unknown_icon(self):
        ok = self.build(self.body("<span>{{icon:check}}</span>"))
        self.assertEqual(ok.returncode, 0, ok.stderr)
        self.assertIn("<svg", (self.out / "page.html").read_text())
        bad = self.build(self.body("<span>{{icon:nosuch}}</span>", "bad.html"))
        self.assertEqual(bad.returncode, 1)
        self.assertIn("nosuch", bad.stderr)

    def test_missing_families_names_the_key(self):
        self.edit_tokens(lambda t: t["type"].pop("families"))
        result = self.build(self.body("<p>x</p>"))
        self.assertEqual(result.returncode, 1)
        self.assertIn("missing tokens.json type.families", result.stderr)
        self.assertNotIn("Traceback", result.stderr)

    def test_font_url_used_when_given(self):
        self.build(self.body("<p>x</p>"))
        self.assertNotIn("fonts.googleapis.com", (self.out / "page.html").read_text())
        self.edit_tokens(lambda t: t["type"].update(fontUrl="https://fonts.example/css?family=X"))
        self.build(self.body("<p>x</p>"))
        self.assertIn('<link rel="stylesheet" href="https://fonts.example/css?family=X">', (self.out / "page.html").read_text())


if __name__ == "__main__":
    unittest.main()

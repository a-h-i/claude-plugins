"""Tests for the style probe aggregate."""
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[2] / "plugins/ui/skills/design-system/scripts/aggregate.py"


def probe(url, radius, components=None):
    return {"url": url, "counts": {"radius": radius, "background": {}, "color": {}, "border": {}, "font": {},
                                   "shadow": {}, "gap": {}, "padding": {}},
            "components": components or {}}


class AggregateTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp)

    def write(self, name, data):
        path = self.tmp / name
        path.write_text(json.dumps(data) if not isinstance(data, str) else data)
        return path

    def run_on(self, *paths):
        return subprocess.run([sys.executable, "-I", str(SCRIPT), *map(str, paths)], capture_output=True, text=True)

    def test_sums_counts_across_probes(self):
        a = self.write("a.json", probe("/a", {"8px": 3}, {"button": {'{"radius":"8px"}': 2}}))
        b = self.write("b.json", probe("/b", {"8px": 2, "4px": 1}, {"button": {'{"radius":"8px"}': 1}}))
        result = self.run_on(a, b)
        self.assertEqual(result.returncode, 0, result.stderr)
        out = json.loads(result.stdout)
        self.assertEqual(dict(out["counts"]["radius"]), {"8px": 5, "4px": 1})
        self.assertEqual(out["components"]["button"]["screens"], 2)
        self.assertEqual(out["components"]["button"]["total"], 3)

    def test_top_values_ordered(self):
        a = self.write("a.json", probe("/a", {"4px": 1, "8px": 7}))
        result = self.run_on(a)
        radius = result.stderr[result.stderr.index("## radius"):]
        self.assertLess(radius.index("8px"), radius.index("4px"))

    def test_rejects_non_probe_json(self):
        bad = self.write("bad.json", {"hello": 1})
        result = self.run_on(bad)
        self.assertEqual(result.returncode, 1)
        self.assertIn("bad.json", result.stderr)
        self.assertNotIn("Traceback", result.stderr)


    def test_rejects_its_own_output(self):
        a = self.write("a.json", probe("/a", {"8px": 3}))
        first = self.run_on(a)
        own = self.write("aggregate.json", first.stdout)
        result = self.run_on(a, own)
        self.assertEqual(result.returncode, 1)
        self.assertIn("aggregate.json", result.stderr)
        self.assertNotIn("Traceback", result.stderr)

if __name__ == "__main__":
    unittest.main()

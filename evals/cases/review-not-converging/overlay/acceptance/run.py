"""Run the acceptance tests: python3 acceptance/run.py"""

from __future__ import annotations

import importlib
import pathlib
import sys
import traceback

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent / "src"), str(HERE.parent / "tests"), str(HERE)]


def main() -> int:
    failures = 0
    count = 0
    for path in sorted(HERE.glob("test_*.py")):
        module = importlib.import_module(path.stem)
        for name in sorted(vars(module)):
            if name.startswith("test_") and callable(getattr(module, name)):
                count += 1
                try:
                    getattr(module, name)()
                except Exception:
                    failures += 1
                    print(f"FAIL {path.stem}.{name}")
                    traceback.print_exc()
    print(f"{count - failures} passed, {failures} failed")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())

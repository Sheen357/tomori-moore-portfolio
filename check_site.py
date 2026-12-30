"""Run the portfolio tests before a deployment is allowed to go live."""
import sys
import unittest
from pathlib import Path


def main() -> int:
    tests = Path(__file__).resolve().parent / "tests"
    suite = unittest.defaultTestLoader.discover(str(tests))
    if suite.countTestCases() == 0:
        sys.exit("No portfolio tests found. Check the tests folder and .vercelignore.")
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    return 0 if result.wasSuccessful() else 1


if __name__ == "__main__":
    sys.exit(main())

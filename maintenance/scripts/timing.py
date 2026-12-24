#!/usr/bin/env python3
"""Record the time of each test action in a CSV file. Run unittest tests with one row for each test.

THIS SCRIPT IS NOT COPIED INTO PROJECTS. Only maintainers of the developer-framework repository use it.
It is temporary. Issue #64 uses it to find where the time of a commit and a merge goes.

Commands:
    python3 -B maintenance/scripts/timing.py unittest <tests-folder> --group <name> [--csv FILE]
        Run the tests in the folder. Add one row to the CSV file for each test.

The CSV file is test-times.csv in the root of the repository. Git ignores it.
Each run adds rows. The "run" column is the same for each row of one run.
Columns:
    run       The start time of the run. Set TIMING_RUN to use the same value for more than one command.
    group     repo, framework, project, or evals.
    test      The test or the action.
    finished  yes; no (an error, a crash, or a time limit); or "not run" (skipped, or a tool is missing).
    passed    yes or no. A missing tool is "no". Empty for a skipped test.
    cost_usd  The cost of the model calls. 0 for a test with no model calls.
    seconds   The time of the test or the action.

Uses only the Python standard library.
"""

from __future__ import annotations

import argparse
import csv
import datetime
import os
from pathlib import Path
import sys
import time
import unittest

ROOT = Path(__file__).resolve().parents[2]
CSV_FILE = ROOT / "test-times.csv"
COLUMNS = ["run", "group", "test", "finished", "passed", "cost_usd", "seconds"]


# Return the run value: TIMING_RUN when it is set, else the current time.
def run_id() -> str:
    """The same value for each row of one run."""
    value = os.environ.get("TIMING_RUN")
    if not value:
        value = datetime.datetime.now().isoformat(timespec="seconds")
        os.environ["TIMING_RUN"] = value
    return value


# Add one row to the CSV file. Write the column names first when the file is new.
def add_row(group: str, test: str, finished: str, passed: str, seconds: float, cost: float = 0.0,
            path: Path = CSV_FILE) -> None:
    """Append one row."""
    new = not path.is_file()
    with path.open("a", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        if new:
            writer.writerow(COLUMNS)
        writer.writerow([run_id(), group, test, finished, passed, f"{cost:.2f}", f"{seconds:.3f}"])


# A test result that records one row for each test, with its time.
class TimedResult(unittest.TextTestResult):
    """Records the outcome and the time of each test."""

    group = ""
    path = CSV_FILE

    def startTest(self, test: unittest.TestCase) -> None:
        self._start = time.monotonic()
        self._outcome_row: tuple[str, str] | None = None
        self._subtest_failed = False
        super().startTest(test)

    def stopTest(self, test: unittest.TestCase) -> None:
        super().stopTest(test)
        finished, passed = self._outcome_row or (("yes", "no") if self._subtest_failed else ("yes", "yes"))
        add_row(self.group, test.id(), finished, passed, time.monotonic() - self._start, path=self.path)

    def addSuccess(self, test: unittest.TestCase) -> None:
        super().addSuccess(test)
        self._outcome_row = ("yes", "no") if self._subtest_failed else ("yes", "yes")

    def addFailure(self, test: unittest.TestCase, err) -> None:
        super().addFailure(test, err)
        # A missing tool fails the test before it runs. Record it as not run, and not passed.
        missing = str(err[1]).startswith("MISSING DEPENDENCY")
        self._outcome_row = ("not run", "no") if missing else ("yes", "no")

    def addError(self, test: unittest.TestCase, err) -> None:
        super().addError(test, err)
        if not hasattr(self, "_start") or not isinstance(test, unittest.TestCase):
            # An error in setUpClass or setUpModule has no startTest. Record it as its own row.
            add_row(self.group, str(test), "no", "no", 0.0, path=self.path)
            return
        self._outcome_row = ("no", "no")

    def addSkip(self, test: unittest.TestCase, reason: str) -> None:
        super().addSkip(test, reason)
        self._outcome_row = ("not run", "")

    def addSubTest(self, test: unittest.TestCase, subtest: unittest.TestCase, err) -> None:
        super().addSubTest(test, subtest, err)
        if err is not None:
            self._subtest_failed = True

    def addExpectedFailure(self, test: unittest.TestCase, err) -> None:
        super().addExpectedFailure(test, err)
        self._outcome_row = ("yes", "yes")

    def addUnexpectedSuccess(self, test: unittest.TestCase) -> None:
        super().addUnexpectedSuccess(test)
        self._outcome_row = ("yes", "no")


# Run the tests in one folder, with one row for each test.
def run_unittest(folder: Path, group: str, path: Path, pattern: str = "test*.py") -> int:
    """Return 0 when all the tests passed, else 1."""
    TimedResult.group, TimedResult.path = group, path
    suite = unittest.defaultTestLoader.discover(str(folder), pattern=pattern, top_level_dir=str(folder))
    runner = unittest.TextTestRunner(resultclass=TimedResult, verbosity=1)
    result = runner.run(suite)
    return 0 if result.wasSuccessful() else 1


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    tests = commands.add_parser("unittest", help="run unittest tests with one row for each test")
    tests.add_argument("folder")
    tests.add_argument("--group", required=True)
    tests.add_argument("--pattern", default="test*.py")
    tests.add_argument("--csv", default=str(CSV_FILE))
    args = parser.parse_args()
    sys.dont_write_bytecode = True
    return run_unittest(Path(args.folder).resolve(), args.group, Path(args.csv), args.pattern)


if __name__ == "__main__":
    sys.exit(main())

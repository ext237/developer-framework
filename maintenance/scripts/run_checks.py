"""Run the repository checks on this computer, one at a time, and show the time of each.

THIS SCRIPT IS NOT COPIED INTO PROJECTS. Only maintainers of the developer-framework repository use it.
Run it only when the owner asks, and before a release. Issue #64 records the reason.

The checks are in three groups:
    repo       The health of this repository: the skill format, framework/chat-skills/, the writing, the token review,
               the tests in maintenance/tests/repo/, and the secret scan. These checks are fast.
    framework  The tests of the scripts that setup copies into projects: the tests in
               maintenance/tests/framework/.
    project    The checks that a project owner runs before a merge, in the local test project:
               maintenance/scripts/project_pass.py.
The evaluation runs use model calls. They are not in this script. See maintenance/scripts/run_evals.py.

Commands:
    python3 -I maintenance/scripts/run_checks.py
        Run the checks of the three groups. Do this before a release. Show one line for each check.
    python3 -I maintenance/scripts/run_checks.py --repo
        Run only the repo checks. Also --framework and --project.
    python3 -I maintenance/scripts/run_checks.py --fast
        Run the three groups, but leave out the browser tests (BROWSER_TESTS). They are slow and need Playwright.
        GitHub runs them when a UI asset file changes. Run the full set before a release.
    python3 -I maintenance/scripts/run_checks.py --browser
        Run only the browser tests. The GitHub "Browser tests" workflow uses this.
    python3 -I maintenance/scripts/run_checks.py --csv
        Also add one row for each test and each action to test-times.csv. Temporary, for issue #64.
        With --csv, the framework tests run one after another, so that each test has its own time.

The repository and framework test files run at the same time, each in its own process. With --csv, they run in sequence.
    python3 -I maintenance/scripts/run_checks.py --verbose
        Also show the full output of each check.
    python3 -I maintenance/scripts/run_checks.py --python-test-timeout 300
        Stop each Python test file after 300 seconds. The default and maximum are 900 seconds.

The checks are the same as the "checks" job in .github/workflows/checks.yml.
Before any check runs, the script finds each tool that the selected groups need. The tests name their tools
in require() calls. When a tool is missing, no check runs. The script stops, names each missing tool and its
install command, and exits 3. Then stop all work. In the next message, tell the owner each missing tool and its
install command, and ask: "Do you want to install it, or should I?" Give the dependency report after that answer,
before an install.

Exit codes: 0 = each check passed, 1 = a check failed, 3 = a tool is missing, so no check ran.
"""

from __future__ import annotations

import argparse
import os
import re
import runpy
import shutil
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BOUNDED = runpy.run_path(str(ROOT / "framework" / "skills" / "definition-of-done" / "scripts" / "bounded_run.py"))
TAIL_LINES = 20
MODULES = ROOT / "maintenance" / "node_modules"
NPM = "cd maintenance && npm ci --ignore-scripts && npx playwright install chromium"

# The one fake token for examples and tests. The secret scan allows only this exact value.
# The same value is in .github/workflows/secrets.yml and in the "Fake secrets" rule of AGENTS.md.
FAKE_TOKEN = "abc123def456"
GITLEAKS_CONFIG = (
    "[extend]\nuseDefault = true\n\n"
    "[[allowlists]]\n"
    "description = \"The one fake token for examples and tests\"\n"
    f"regexes = [\"^{FAKE_TOKEN}[^A-Za-z0-9]*$\"]\n"
)

# Each tool that a check or a test needs: how to find it, and its install command.
TOOLS = {
    "git": (lambda: shutil.which("git"), "brew install git"),
    "gitleaks": (lambda: shutil.which("gitleaks"), "brew install gitleaks"),
    "node": (lambda: shutil.which("node"), "brew install node"),
    "php": (lambda: shutil.which("php"), "brew install php"),
    "ruff": (lambda: shutil.which("ruff"), "brew install ruff"),
    "uv": (lambda: shutil.which("uv"), "brew install uv"),
    "pytest": (lambda: shutil.which("pytest"), "pipx install pytest"),
    "Playwright in maintenance/": (lambda: (MODULES / "@playwright" / "test").is_dir(), NPM),
    "Playwright and axe-core in maintenance/": (lambda: (MODULES / "@playwright" / "test").is_dir()
                                                and (MODULES / "axe-core").is_dir(), NPM),
}
# The tools of the checks that are not unit tests. The unit tests name their tools in require() calls.
GROUP_TOOLS = {"repo": ["git", "gitleaks"], "framework": [], "project": ["git", "gitleaks", "pytest", "uv", "ruff"]}
TEST_FOLDERS = {"repo": "maintenance/tests/repo", "framework": "maintenance/tests/framework"}
# The framework test files that start a browser. They are slow, and they need Playwright.
# --fast leaves them out, and the GitHub "Browser tests" workflow runs them when a UI asset file changes.
BROWSER_TESTS = ("test_ui_assets.py", "test_check_images.py")
# A missing tool in the output of a check. Two formats: "MISSING DEPENDENCY: php." and "MISSING DEPENDENCY gitleaks (needed by ...)".
MISSING_TOOL = re.compile(r"MISSING DEPENDENCY:? ([@A-Za-z][\w@/+.-]*?)(?=[.:](?:\s|$)|\s\()")


# Find each missing tool in the output of a check.
def missing_in_output(output: str) -> set[str]:
    return set(MISSING_TOOL.findall(output))
REQUIRE = re.compile(r'require\(self, [^,]+, "([^"]+)"')


# Return each missing tool, with the groups that need it. A tool that is not in TOOLS is missing too.
# framework_files names the framework test files that run. None means each file. Only those files give tools.
def missing_tools(groups: list[str], framework_files: list[str] | None = None) -> dict[str, list[str]]:
    needed: dict[str, list[str]] = {}
    for group in groups:
        names = list(GROUP_TOOLS[group])
        if group in TEST_FOLDERS:
            for path in sorted((ROOT / TEST_FOLDERS[group]).glob("test_*.py")):
                if group == "framework" and framework_files is not None and path.name not in framework_files:
                    continue
                names += REQUIRE.findall(path.read_text(encoding="utf-8"))
        for name in names:
            needed.setdefault(name, [])
            if group not in needed[name]:
                needed[name].append(group)
    return {name: used for name, used in needed.items() if name not in TOOLS or not TOOLS[name][0]()}


def markdown_files() -> list[str]:
    # Get the Markdown files that Git tracks. Do not include framework/chat-skills/ and the CLAUDE.md template.
    out = subprocess.run(["git", "ls-files", "*.md"], cwd=ROOT, capture_output=True, text=True, check=True)
    skip = ("framework/chat-skills/", "setup/templates/CLAUDE-template.md")
    return [f for f in out.stdout.splitlines() if not f.startswith(skip)]


def repo_checks() -> list[tuple[str, list[str] | tuple | None]]:
    py = sys.executable
    items: list[tuple[str, list[str] | tuple | None]] = [
        ("Skill format", [py, "-I", "maintenance/scripts/check_skills.py"]),
        ("Chat versions in framework/chat-skills/", [py, "-I", "maintenance/scripts/bundle_skills.py", "--check"]),
        ("Writing", [py, "-I", "framework/skills/asd-ste100/scripts/check_writing.py", *markdown_files()]),
        ("Token review open items", [py, "-I", "maintenance/scripts/token_review.py", "open-items"]),
        ("Repo tests", ("python-files", framework_files(folder=ROOT / TEST_FOLDERS["repo"]), "repo")),
    ]
    # missing_tools() stops the run before this check when Gitleaks is missing.
    # As in .github/workflows/secrets.yml: the config and the ignore folder are outside the checkout, so the
    # scanned files cannot turn off the scan. The config allows only the one fake token, FAKE_TOKEN.
    scan = Path(tempfile.mkdtemp(prefix="gitleaks-"))
    (scan / "gitleaks.toml").write_text(GITLEAKS_CONFIG, encoding="utf-8")
    (scan / "ignore").mkdir()
    items.append(("Secret scan (Gitleaks)", ["gitleaks", "git", "--redact", "--no-banner", "--ignore-gitleaks-allow",
                                             "--config", str(scan / "gitleaks.toml"),
                                             "--gitleaks-ignore-path", str(scan / "ignore"), "."]))
    return items


# Return the names of the framework test files that run. mode: "all", "fast" (no browser tests), or "browser" (only those).
def framework_files(mode: str = "all", folder: Path | None = None) -> list[str]:
    names = sorted(path.name for path in (folder or ROOT / TEST_FOLDERS["framework"]).glob("test_*.py"))
    if mode == "fast":
        return [name for name in names if name not in BROWSER_TESTS]
    if mode == "browser":
        return [name for name in names if name in BROWSER_TESTS]
    return names


# Return one plan entry. The runner uses serial execution for --csv.
def framework_checks(mode: str = "all", serial: bool = False) -> list[tuple[str, list[str] | tuple | None]]:
    label = {"all": "Framework tests", "fast": "Framework tests (without browser tests)", "browser": "Framework browser tests"}[mode]
    return [(label, ("python-files", framework_files(mode), "framework"))]


# Run each test file in its own process, all at the same time. Return one result for all of them.
# The output lists each file. It also shows the full output of each file that failed.
def run_parallel(files: list[str], folder: Path | None = None, timeout: int = 900,
                 timed: bool = False, group: str = "framework") -> subprocess.CompletedProcess:
    folder = folder or ROOT / TEST_FOLDERS["framework"]

    def run_one(name: str) -> subprocess.CompletedProcess:
        command = [sys.executable, "-B", "-m", "unittest", "discover", "-s", str(folder), "-p", name]
        if timed:
            command = [sys.executable, "-B", "maintenance/scripts/timing.py", "unittest", str(folder),
                       "--group", group, "--pattern", name]
        started = time.monotonic()
        result = BOUNDED["run_bounded"](command, ROOT, timeout=timeout)
        if time.monotonic() - started > BOUNDED["TARGET_SECONDS"]:
            result.stderr += "\nExceeded the 300-second target."
        # Python 3.10 and 3.11 exit with 0 when no test ran. A misspelled file name must not pass.
        if result.returncode == 0 and "Ran 0 tests" in result.stderr + result.stdout:
            return subprocess.CompletedProcess(command, 1, result.stdout, result.stderr + "\nNo test ran in " + name)
        return result

    if not files:
        return subprocess.CompletedProcess(files, 1, "No test file ran. The list of test files is empty.", "")
    if timed:
        results = [run_one(name) for name in files]
    else:
        with ThreadPoolExecutor(max_workers=min(len(files), os.cpu_count() or 4)) as pool:
            results = list(pool.map(run_one, files))
    lines = [f"{'FAIL' if result.returncode else 'ok  '} {name}" for name, result in zip(files, results)]
    lines += [f"NOTE {name}: exceeded the 300-second target" for name, result in zip(files, results)
              if "Exceeded the 300-second target." in result.stderr]
    for name, result in zip(files, results):
        if result.returncode:
            lines += ["", f"--- {name} ---", (result.stdout + result.stderr).rstrip()]
    return subprocess.CompletedProcess(files, 1 if any(result.returncode for result in results) else 0, "\n".join(lines), "")


def project_checks() -> list[tuple[str, list[str] | None]]:
    return [("Project pass", [sys.executable, "-I", "maintenance/scripts/project_pass.py"])]


# With --csv, each test group and the project pass add their own rows: one for each test or action.
def with_csv(name: str, cmd: list[str]) -> list[str]:
    py = sys.executable
    folders = {"Repo tests": ("maintenance/tests/repo", "repo"), "Framework tests": ("maintenance/tests/framework", "framework")}
    if name in folders:
        folder, group = folders[name]
        return [py, "-B", "maintenance/scripts/timing.py", "unittest", folder, "--group", group]
    if name == "Project pass":
        return [*cmd, "--csv"]
    return cmd


GROUPS = {"Skill format": "repo", "Chat versions in framework/chat-skills/": "repo", "Writing": "repo", "Token review open items": "repo",
          "Repo tests": "repo", "Secret scan (Gitleaks)": "repo", "Framework tests": "framework", "Project pass": "project",
          "Framework tests (without browser tests)": "framework", "Framework browser tests": "framework"}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--repo", action="store_true", help="run only the repo checks")
    group.add_argument("--framework", action="store_true", help="run only the framework checks")
    group.add_argument("--project", action="store_true", help="run only the project pass")
    group.add_argument("--browser", action="store_true", help="run only the browser tests")
    parser.add_argument("--fast", action="store_true", help="leave out the browser tests")
    parser.add_argument("--csv", action="store_true", help="add one row for each test and action to test-times.csv")
    parser.add_argument("--verbose", action="store_true", help="show the full output of each check")
    parser.add_argument("--python-test-timeout", type=int, default=900, help="seconds per Python test file, 1 to 900")
    args = parser.parse_args()
    if not 1 <= args.python_test_timeout <= 900:
        parser.error("--python-test-timeout must be 1 to 900 seconds")
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import timing

    # Select the groups. With no group option, run the three groups.
    every = not (args.repo or args.framework or args.project or args.browser)
    mode = "browser" if args.browser else "fast" if args.fast else "all"
    selected: list[tuple[str, list[str] | tuple | None]] = []
    if every or args.repo:
        selected += repo_checks()
    if every or args.framework or args.browser:
        selected += framework_checks(mode, serial=args.csv and mode == "all")
    if every or args.project:
        selected += project_checks()
    if args.csv:
        timing.run_id()

    # Find each tool first. When one is missing, run no check: the run would only fail.
    groups = [group for group, chosen in (("repo", args.repo), ("framework", args.framework or args.browser), ("project", args.project))
              if every or chosen]
    missing = missing_tools(groups, framework_files(mode))
    if missing:
        line = "=" * 72
        print(f"{line}\nSTOPPED: no check ran. {len(missing)} tool(s) are missing:")
        for name, used in missing.items():
            install = TOOLS[name][1] if name in TOOLS else "add the tool to TOOLS in maintenance/scripts/run_checks.py"
            print(f"  MISSING DEPENDENCY {name} (needed by the {', '.join(used)} checks): {install}")
        print("Agent: stop all work now. Do not look up versions, and do not try another way to run the checks.")
        print("In your next message, tell the owner each missing tool and its install command, and ask:")
        print('"Do you want to install it, or should I?"')
        print("Give the dependency report (the dependencies skill) after the owner answers, before an install.")
        print(line)
        return 3

    failed: list[str] = []
    missing: set[str] = set()
    total = 0.0
    for name, cmd in selected:
        start = time.monotonic()
        if isinstance(cmd, tuple):
            result = run_parallel(cmd[1], ROOT / TEST_FOLDERS[cmd[2]], timeout=args.python_test_timeout,
                                  timed=args.csv, group=cmd[2])
        else:
            result = subprocess.run(with_csv(name, cmd) if args.csv else cmd, cwd=ROOT, capture_output=True, text=True)
        seconds = time.monotonic() - start
        total += seconds
        status = "PASS" if result.returncode == 0 else "FAIL"
        if args.csv:
            # One row for the whole check. A test group or the project pass also has a row for each test or action.
            label = name if name not in ("Repo tests", "Framework tests", "Project pass") else f"(all) {name}"
            timing.add_row(GROUPS[name], label, "yes", "yes" if result.returncode == 0 else "no", seconds)
        print(f"{status:<6} {seconds:7.1f}s  {name}", flush=True)
        output = (result.stdout + result.stderr).rstrip()
        if args.verbose and output:
            print(output)
        elif result.returncode != 0 and output:
            # Show only the end of the output of a failed check.
            print("\n".join(output.splitlines()[-TAIL_LINES:]))
        elif output:
            for line in output.splitlines():
                if line.startswith("NOTE "):
                    print(line)
        if result.returncode != 0:
            failed.append(name)
        # Find each missing tool in the output, also in the lines that are not shown.
        if "TIMEOUT:" not in output:
            missing.update(missing_in_output(output))

    # End with one summary that a person sees without reading the lines above.
    line = "=" * 72
    print(line)
    if not failed:
        print(f"CHECKS PASS: each check passed, in {total:.1f} seconds.")
    else:
        print(f"CHECKS BLOCKED: {len(failed)} check(s) failed: {', '.join(failed)}. Time: {total:.1f} seconds.")
        if missing:
            print(f"  MISSING DEPENDENCY: {', '.join(sorted(missing))}. Tell the owner now, and ask about each install.")
        print("Run the failed checks with --verbose to see each failure.")
    print(line)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())

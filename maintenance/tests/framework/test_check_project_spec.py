"""Tests for the project spec checker.

THIS TEST FILE IS NOT COPIED INTO PROJECTS. Only maintainers of the developer-framework repository use this test file.

This test file checks that the project spec checker still finds each problem correctly.
The checker is framework/skills/docs-features/scripts/check_project_spec.py. Projects run the checker on
docs/project/PROJECT.md and the documents that link to it.

How to run this test file:
    Run this test on request. If this test changes, ask the user to queue time for a test run. Don't run until asked/authorized.

    Run this test file only:  python3 -I maintenance/tests/framework/test_check_project_spec.py
    Run all the framework tests:  python3 -B -m unittest discover -s maintenance/tests/framework
"""

from __future__ import annotations

from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[3] / "framework" / "skills" / "docs-features" / "scripts" / "check_project_spec.py"


# Return the text of an Approved project spec that passes each check.
def spec(**parts: str) -> str:
    """Each keyword replaces one part, such as status="Draft" or goals="...". """
    values = {
        "status": "Approved",
        "approved": "Owner, 2026-12-10.",
        "done": "None.",
        "summary": "A directory page for the tenants of one building.",
        "goals": ("**JAMES-G01** Visitors find a business without help.\n**Measure:** Median time to find a listing\n"
                  "**Target:** Under 60 seconds\n**Method:** Test with 5 people\n**By:** 2027-03-01\n"),
        "map": "| 1 | [JAMES-001](../milestones/milestone-1/JAMES-001-search/) | Search | JAMES-G01 | None |\n",
        "premortem": "2026-12-09",
        "risks": "| The client sends no tenant list. | feasibility | Joe | Ask for the list in week 1. |\n",
        "open": "**JAMES-O01** [closed] Which fields to show?\n**Blocking:** yes\n**Decision:** Name and unit.\n",
        "targets": "**JAMES-N01** Each page meets WCAG 2.2 AA.\n",
        "size": "3 features, 30 requirements, 10 tasks.",
        "extra": "",
    }
    values.update(parts)

    # Each map row gets milestone 1, unless the row already has 6 cells.
    rows = "".join(line + (" 1 |\n" if line.count("|") == 6 else "\n") for line in values["map"].splitlines())
    return f"""# Project: Building directory

Why the project exists.

**Status:** {values['status']}
**Approved by:** {values['approved']}
**Owner:** Joe
**Last review:** 2026-12-10
**Done at last review:** {values['done']}
**Milestone 1 size:** {values['size']}

## Summary

{values['summary']}

## Problem

Visitors ask the front desk where each business is.

## Users and stakeholders

| Person or group | Role | What they need |
| --- | --- | --- |
| Visitors | Users | Find a business |

## Goals

{values['goals']}
## Non-goals

| Non-goal | Reason |
| --- | --- |
| Online booking. | The tenants use their own systems. |

## Constraints

**JAMES-C01** Runs on SiteGround with PHP 8.2 or later.

## Quality targets

{values['targets']}
## Feature map

| Rank | Feature | Name | Serves | Depends on | Milestone |
| --- | --- | --- | --- | --- | --- |
{rows}
## Milestones

| Milestone | What it delivers |
| --- | --- |
| 1 | Search. |
| Later | Import. |

## Assumptions

None.

## Risks

**Pre-mortem:** {values['premortem']}

| Risk | Type | Owner | Plan |
| --- | --- | --- | --- |
{values['risks']}
## Open items

{values['open']}
## Glossary

None.

## Sources

| File | Summary | Read on |
| --- | --- | --- |
| docs/intake/client-email.md | The client asks for a directory. | 2026-12-08 |

## Changes

| Date | Change | Reason | Approved by |
| --- | --- | --- | --- |
| 2026-12-10 | First version. | New project. | Joe |
{values['extra']}"""


# Return the text of the index with one row for each (feature, name, status).
def index(rows: list[tuple[str, str, str]]) -> str:
    lines = "".join(f"| [{fid}](milestones/milestone-1/{fid}-x/) | {name} | {status} |\n" for fid, name, status in rows)
    return f"# Docs\n\n**Project code:** JAMES\n\n| Feature | Name | Status |\n| --- | --- | --- |\n{lines}"


QA = "# JAMES-001-QA: Search\n\nTests.\n\n**Status:** Approved\n\n**JAMES-001-Q01** Keyboard only.\n**Covers:** JAMES-001-R01, JAMES-N01\n"
SPEC = "# JAMES-001-FEATURE: Search\n\nSearch.\n\n**Status:** {status}\n**Goals:** {goals}\n\n**JAMES-001-R01** The page must list each tenant.\n"


class ProjectSpecTest(unittest.TestCase):
    """Each test writes a small project, runs the checker, and reads its output."""

    def setUp(self) -> None:
        self.folder = tempfile.TemporaryDirectory()
        self.docs = Path(self.folder.name) / "docs"
        self.write("project/PROJECT.md", spec())
        self.write("README.md", index([("JAMES-001", "Search", "Approved")]))
        self.write("features/JAMES-001-search/JAMES-001-FEATURE.md", SPEC.format(status="Approved", goals="JAMES-G01"))
        self.write("features/JAMES-001-search/JAMES-001-QA.md", QA)

    def tearDown(self) -> None:
        self.folder.cleanup()

    # Write one file below the docs folder.
    def write(self, name: str, text: str) -> None:
        if name.startswith("features/"):
            name = name.replace("features/", "milestones/milestone-1/", 1)
        path = self.docs / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    # Run the checker. Return the exit code and the output.
    def run_check(self) -> tuple[int, str]:
        result = subprocess.run([sys.executable, "-I", str(SCRIPT), str(self.docs)], capture_output=True, text=True, check=False)
        return result.returncode, result.stderr + result.stdout

    def test_good_spec_passes(self) -> None:
        code, output = self.run_check()
        self.assertEqual(code, 0, output)
        self.assertIn("0 failures; 0 warnings", output)

    def test_no_spec_is_exit_2(self) -> None:
        (self.docs / "project" / "PROJECT.md").unlink()
        self.assertEqual(self.run_check()[0], 2)

    def test_goals_cannot_be_none_and_sections_cannot_be_empty(self) -> None:
        self.write("project/PROJECT.md", spec(goals="None.\n", map="").replace("## Glossary\n\nNone.\n", "## Glossary\n\n"))
        code, output = self.run_check()
        self.assertEqual(code, 1)
        self.assertIn("section \"Goals\" cannot be \"None.\"", output)
        self.assertIn("section \"Glossary\" is empty", output)

    def test_related_feature_dependencies_match_the_map(self) -> None:
        self.write("README.md", index([("JAMES-001", "Search", "Approved"), ("JAMES-002", "Import", "Approved")]))
        rows = ("| 2 | JAMES-001 | Search | JAMES-G01 | None |\n"
                "| 1 | JAMES-002 | Import | JAMES-C01 | None |\n")
        self.write("project/PROJECT.md", spec(map=rows))
        self.write("features/JAMES-002-import/JAMES-002-FEATURE.md",
                   SPEC.format(status="Approved", goals="JAMES-C01").replace("JAMES-001", "JAMES-002"))
        feature = SPEC.format(status="Approved", goals="JAMES-G01") + (
            "\n## Related\n\n| Document | Type | Relation |\n| --- | --- | --- |\n"
            "| [Import](../JAMES-002-import/JAMES-002-FEATURE.md) | Depends on | Supplies the directory. |\n"
            "| [Notes](../JAMES-001-search/notes.md) | Related | Reference only. |\n")
        self.write("features/JAMES-001-search/JAMES-001-FEATURE.md", feature)
        code, output = self.run_check()
        self.assertEqual(code, 0, output)
        self.assertIn("only in Related: JAMES-002", output)
        self.write("project/PROJECT.md", spec(map=rows.replace("Search | JAMES-G01 | None", "Search | JAMES-G01 | JAMES-002")))
        code, output = self.run_check()
        self.assertEqual(code, 0, output)
        self.assertNotIn("feature dependencies differ", output)

    def test_feature_spec_warns_when_it_omits_a_mapped_constraint(self) -> None:
        rows = "| 1 | JAMES-001 | Search | JAMES-G01, JAMES-C01 | None |\n"
        self.write("project/PROJECT.md", spec(map=rows))
        code, output = self.run_check()
        self.assertEqual(code, 0, output)
        self.assertIn("JAMES-C01 is in the Serves column", output)

    def test_goals_and_numbered_assumptions_can_link_to_cases(self) -> None:
        text = spec().replace("**Method:** Test with 5 people", "**Method:** Test with 5 people\n**Verification:** Pending.")
        text = text.replace("## Assumptions\n\nNone.", "## Assumptions\n\n"
                            "| ID | Assumption | Test | By | Verification |\n"
                            "| --- | --- | --- | --- | --- |\n"
                            "| JAMES-A01 | The source has unit numbers. | Check a sample. | 2027-02-01 | Pending. |")
        self.write("project/PROJECT.md", text)
        code, output = self.run_check()
        self.assertEqual(code, 0, output)
        self.assertIn("JAMES-G01 has no verification reference", output)
        self.assertIn("JAMES-A01 has no verification reference", output)

        qa = QA.replace("JAMES-N01", "JAMES-N01, JAMES-G01, JAMES-A01")
        self.write("features/JAMES-001-search/JAMES-001-QA.md", qa)
        code, output = self.run_check()
        self.assertEqual(code, 0, output)
        self.assertIn("0 failures; 0 warnings", output)

        self.write("features/JAMES-001-search/JAMES-001-QA.md", qa.replace("JAMES-A01", "JAMES-A02"))
        code, output = self.run_check()
        self.assertEqual(code, 1, output)
        self.assertIn("JAMES-A02, which is not an active assumption", output)

    def test_retired_assumption_needs_no_verification(self) -> None:
        text = spec().replace(
            "## Assumptions\n\nNone.",
            "## Assumptions\n\n| ID | Assumption | Test | By | Verification |\n"
            "| --- | --- | --- | --- | --- |\n"
            "| JAMES-A01 [retired] | An old source supplies unit numbers. | | | |",
        )
        self.write("project/PROJECT.md", text)
        code, output = self.run_check()
        self.assertEqual(code, 0, output)
        self.assertIn("0 failures; 0 warnings", output)

    def test_spec_needs_no_deadlines(self) -> None:
        # No goal date and no test-by date. A legacy **By:** line, as in spec(), also passes.
        goals = spec().split("## Goals\n\n")[1].split("## Non-goals")[0].replace("**By:** 2027-03-01\n", "")
        text = spec(goals=goals).replace("## Assumptions\n\nNone.", "## Assumptions\n\n"
                                         "| ID | Assumption | Test | Verification |\n"
                                         "| --- | --- | --- | --- |\n"
                                         "| JAMES-A01 | The source has unit numbers. | Check a sample. | JAMES-001-Q01 |")
        self.write("project/PROJECT.md", text)
        code, output = self.run_check()
        self.assertEqual(code, 0, output)
        self.assertNotIn("date", output)

    def test_accessibility_target_is_required(self) -> None:
        code, output = self.run_check_with_code(targets="**JAMES-N01** Each page loads in under 2 seconds.\n")
        self.assertEqual(code, 1, output)
        self.assertIn("no quality target for accessibility", output)

    def test_project_threat_summary_is_optional_and_recognized(self) -> None:
        text = spec().replace("## Changes", "## Data and threat summary\n\n"
                              "The directory includes business names. Tests use synthetic records.\n\n## Changes")
        self.write("project/PROJECT.md", text)
        code, output = self.run_check()
        self.assertEqual(code, 0, output)
        self.assertIn("0 failures; 0 warnings", output)

    def test_goal_needs_fields_and_a_number(self) -> None:
        goal = "**JAMES-G01** Build a search page.\n**Measure:** Time\n**Target:** Short\n**Method:** Test\n"
        output = self.run_check_with(goals=goal)
        self.assertNotIn("**By:**", output)
        self.assertIn("JAMES-G01 **Target:** has no number", output)
        self.assertIn("WARN", output)
        self.assertIn("reads like a feature", output)

    def test_proposed_value_blocks_approval_and_warns_in_a_draft(self) -> None:
        goals = spec().split("## Goals\n\n")[1].split("## Non-goals")[0].replace("Under 60 seconds", "Under 60 seconds (proposed)")
        output = self.run_check_with(goals=goals)
        self.assertIn("FAIL", output)
        self.assertIn("1 value(s) are marked (proposed)", output)
        self.write("project/PROJECT.md", spec(goals=goals, status="Draft", approved="Not approved."))
        self.write("features/JAMES-001-search/JAMES-001-FEATURE.md", SPEC.format(status="Draft", goals="JAMES-G01"))
        code, output = self.run_check()
        self.assertEqual(code, 0, output)
        self.assertIn("WARN", output)

    def test_blocking_open_item_and_missing_premortem_block_approval(self) -> None:
        output = self.run_check_with(open="**JAMES-O01** Which fields?\n**Blocking:** yes\n", premortem="Not done.")
        self.assertIn("blocking open item JAMES-O01 is not closed", output)
        self.assertIn("**Pre-mortem:** has no date", output)
        output = self.run_check_with(open="**JAMES-O01** Which fields?\n")
        self.assertIn("JAMES-O01 needs **Blocking:** yes or no", output)

    def test_risk_needs_a_known_type_and_an_owner(self) -> None:
        output = self.run_check_with(risks="| Slow host. | money |  | Move. |\n")
        self.assertIn("type must be one of", output)
        self.assertIn("needs an owner and a plan", output)

    def test_feature_map_dependencies_loops_and_ranks(self) -> None:
        rows = ("| 1 | JAMES-001 | Search | JAMES-G01 | JAMES-002 |\n| 2 | JAMES-002 | Import | JAMES-C01 | JAMES-001 |\n"
                "| 3 | JAMES-003 | Map | JAMES-G09 | JAMES-007 |\n")
        self.write("README.md", index([("JAMES-001", "Search", "Approved"), ("JAMES-002", "Import", "Draft"), ("JAMES-003", "Map", "Draft")]))
        code, output = self.run_check_with_code(map=rows)
        self.assertEqual(code, 1)
        self.assertIn("JAMES-001 is in a dependency loop", output)
        self.assertIn("JAMES-003 depends on JAMES-007, which is not in the feature map", output)
        self.assertIn("JAMES-003 serves JAMES-G09, which is not an active goal or constraint", output)
        self.assertIn("JAMES-001 (rank 1) depends on JAMES-002 (rank 2)", output)

    def test_each_goal_needs_a_feature(self) -> None:
        output = self.run_check_with(map="| 1 | JAMES-001 | Search | JAMES-C01 | None |\n")
        self.assertIn("FAIL", output)
        self.assertIn("no feature serves JAMES-G01", output)

    def test_map_and_index_list_the_same_features(self) -> None:
        self.write("README.md", index([("JAMES-001", "Find", "Done"), ("JAMES-002", "Import", "Draft")]))
        code, output = self.run_check()
        self.assertEqual(code, 1)
        self.assertIn("JAMES-002 is in docs/README.md but not in the feature map", output)
        self.assertIn("JAMES-001 name is \"Search\" in the map and \"Find\" in the index", output)
        self.assertIn("JAMES-001 is Done but not on **Done at last review:**", output)

    def test_req_rules(self) -> None:
        self.write("features/JAMES-001-search/JAMES-001-FEATURE.md", SPEC.format(status="Approved", goals="JAMES-G07").replace("**Goals:** JAMES-G07\n", ""))
        self.assertIn("no **Goals:** line", self.run_check()[1])
        self.write("features/JAMES-001-search/JAMES-001-FEATURE.md", SPEC.format(status="Approved", goals="JAMES-G07"))
        self.assertIn("names JAMES-G07, which is not an active goal or constraint", self.run_check()[1])
        self.write("project/PROJECT.md", spec(status="Draft", approved="Not approved."))
        self.write("features/JAMES-001-search/JAMES-001-FEATURE.md", SPEC.format(status="Approved", goals="JAMES-G01"))
        self.assertIn("the feature spec is Approved, but docs/project/PROJECT.md is not Approved", self.run_check()[1])

    def test_quality_target_needs_a_case(self) -> None:
        self.write("features/JAMES-001-search/JAMES-001-QA.md", QA.replace(", JAMES-N01", ", JAMES-N05"))
        code, output = self.run_check()
        self.assertEqual(code, 1)
        self.assertIn("names JAMES-N05, which is not an active quality target", output)
        self.assertIn("WARN", output)
        self.assertIn("no QA or SEC case covers JAMES-N01", output)

    def test_new_intake_file_is_reported(self) -> None:
        self.write("intake/client-email.md", "Listed.")
        self.write("intake/second-email.md", "Not listed.")
        code, output = self.run_check()
        self.assertEqual(code, 1, output)
        self.assertIn("FAIL", output)
        self.assertIn("second-email.md: new source, not read", output)
        self.assertNotIn("client-email.md: new source", output)

        # In a Draft, an unread source is a warning only.
        self.write("project/PROJECT.md", spec(status="Draft", approved="Not approved."))
        self.write("features/JAMES-001-search/JAMES-001-FEATURE.md", SPEC.format(status="Draft", goals="JAMES-G01"))
        code, output = self.run_check()
        self.assertEqual(code, 0, output)
        self.assertIn("WARN", output)
        self.assertIn("second-email.md: new source, not read", output)

    def test_each_feature_needs_a_milestone(self) -> None:
        code, output = self.run_check_with_code(map="| 1 | JAMES-001 | Search | JAMES-G01 | None |  |\n")
        self.assertEqual(code, 1, output)
        self.assertIn("JAMES-001 has no milestone", output)
        code, output = self.run_check_with_code(map="| 1 | JAMES-001 | Search | JAMES-G01 | None | Someday |\n")
        self.assertEqual(code, 1, output)
        self.assertIn("milestone \"Someday\" is not in the Milestones table", output)

    def test_feature_folder_must_match_the_milestone(self) -> None:
        source = self.docs / "milestones" / "milestone-1" / "JAMES-001-search"
        target = self.docs / "milestones" / "milestone-2" / "JAMES-001-search"
        target.parent.mkdir(parents=True)
        source.rename(target)
        code, output = self.run_check()
        self.assertEqual(code, 1, output)
        self.assertIn("feature belongs in milestone-1", output)

    def test_milestones_use_numbers(self) -> None:
        text = spec().replace("| 1 | Search. |", "| First release | Search. |")
        self.write("project/PROJECT.md", text)
        code, output = self.run_check()
        self.assertEqual(code, 1, output)
        self.assertIn("milestone must be a positive number", output)

    def test_milestone_size_is_needed_for_approval(self) -> None:
        code, output = self.run_check_with_code(size="Not set.")
        self.assertEqual(code, 1, output)
        self.assertIn("**Milestone 1 size:** must give the number of features, requirements, and tasks", output)
        self.write("project/PROJECT.md", spec(size="Not set.", status="Draft", approved="Not approved."))
        self.write("features/JAMES-001-search/JAMES-001-FEATURE.md", SPEC.format(status="Draft", goals="JAMES-G01"))
        code, output = self.run_check()
        self.assertEqual(code, 0, output)
        self.assertIn("WARN", output)

    def test_milestone_one_over_its_size_fails(self) -> None:
        tasks = "features/JAMES-001-search/tasks/JAMES-001-T0{}-part.md"
        self.write(tasks.format(1), "# Task\n\n**Status:** Ready\n")
        self.write(tasks.format(2), "# Task\n\n**Status:** Ready\n")
        self.write(tasks.format(3), "# Task\n\n**Status:** Retired\n")

        # 2 active tasks are 200 percent of a milestone size of 1. The Retired task does not count.
        code, output = self.run_check_with_code(size="1 feature, 1 requirement, 1 task.")
        self.assertEqual(code, 1, output)
        self.assertIn("milestone 1 has 2 tasks, more than 125 percent of the milestone size of 1", output)
        self.assertNotIn("requirements, more than", output)
        code, output = self.run_check_with_code(size="1 feature, 1 requirement, 2 tasks.")
        self.assertEqual(code, 0, output)

    def test_planned_map_rows_count_before_the_task_files(self) -> None:
        # The map is planned first. 4 rows count, with only 1 task file. The Retired row does not count.
        self.write("features/JAMES-001-search/tasks/JAMES-001-T01-part.md", "# Task\n\n**Status:** Ready\n")
        self.write("features/JAMES-001-search/JAMES-001-TASKS.md",
                   "# JAMES-001-TASKS: Search\n\n**Status:** Approved\n\n"
                   "| Task | Title | Result | Covers | Depends on | Estimate | Tier | Status |\n"
                   "| --- | --- | --- | --- | --- | --- | --- | --- |\n"
                   + "".join(f"| JAMES-001-T0{n} | Part | Saved. | JAMES-001-R01 | None | 30 min | t2 | Draft |\n" for n in range(1, 5))
                   + "| JAMES-001-T05 | Old | Saved. | JAMES-001-R01 | None | 30 min | t2 | Retired |\n")
        code, output = self.run_check_with_code(size="1 feature, 1 requirement, 3 tasks.")
        self.assertEqual(code, 1, output)
        self.assertIn("milestone 1 has 4 tasks, more than 125 percent of the milestone size of 3", output)
        code, output = self.run_check_with_code(size="1 feature, 1 requirement, 4 tasks.")
        self.assertEqual(code, 0, output)

    def test_later_milestone_is_not_in_the_milestone_size(self) -> None:
        self.write("README.md", index([("JAMES-001", "Search", "Approved"), ("JAMES-002", "Import", "Draft")]))
        rows = "| 1 | JAMES-001 | Search | JAMES-G01 | None |\n| 2 | JAMES-002 | Import | JAMES-C01 | None | Later |\n"
        code, output = self.run_check_with_code(map=rows, size="1 feature, 1 requirement, 0 tasks.")
        self.assertEqual(code, 0, output)
        self.assertNotIn("more than 125 percent", output)

    def test_readable_sections_have_no_code_text(self) -> None:
        code, output = self.run_check_with_code(summary="The `directory.php` page is fast.")
        self.assertEqual(code, 0, output)
        self.assertIn("\"Summary\" has code text or a file path", output)
        self.assertIn("vague word \"fast\"", output)

    def test_decision_records_and_spec_stay_in_sync(self) -> None:
        record = ("# JAMES-ADR-001: Use MySQL\n\nThe database.\n\n**Status:** Accepted\n"
                  "**Stated in:** [architecture.md](../architecture.md), \"Services and storage\"\n")
        self.write("project/decisions/JAMES-ADR-001-use-mysql.md", record)
        self.assertIn("does not link to a file that exists", self.run_check()[1])
        self.write("project/architecture.md", "# Architecture\n\n## Services\n\nMySQL.\n")
        output = self.run_check()[1]
        self.assertIn("names the section \"Services and storage\"", output)
        self.assertIn("does not link to JAMES-ADR-001-use-mysql.md", output)
        self.write("project/architecture.md", "# Architecture\n\n## Services and storage\n\nMySQL ([JAMES-ADR-001](decisions/JAMES-ADR-001-use-mysql.md)).\n")
        self.assertEqual(self.run_check()[0], 0)
        self.write("project/decisions/JAMES-ADR-001-use-mysql.md", record.replace("Accepted", "Replaced"))
        self.assertIn("which is Replaced", self.run_check()[1])

    # Write the spec with the given parts. Return the output of the checker.
    def run_check_with(self, **parts: str) -> str:
        return self.run_check_with_code(**parts)[1]

    # Write the spec with the given parts. Return the exit code and the output of the checker.
    def run_check_with_code(self, **parts: str) -> tuple[int, str]:
        self.write("project/PROJECT.md", spec(**parts))
        return self.run_check()


if __name__ == "__main__":
    unittest.main()

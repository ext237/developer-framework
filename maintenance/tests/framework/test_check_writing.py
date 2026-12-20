"""Tests for the writing checker.

THIS TEST FILE IS NOT COPIED INTO PROJECTS. Only maintainers of the developer-framework repository use this test file.

This test file checks that the asd-ste100 writing checker still finds each problem correctly.
The checker is framework/skills/asd-ste100/scripts/check_writing.py. Projects run the checker on their Markdown documents.
The developer-framework repository also runs the checker on its own Markdown documents.

How to run this test file:
    Run this test on request. If this test changes, ask the user to queue time for a test run. Don't run until asked/authorized.

    Run this test file only:  python3 -I maintenance/tests/framework/test_check_writing.py
    Run all the framework tests:  python3 -B -m unittest discover -s maintenance/tests/framework
"""

from __future__ import annotations

from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[3] / "framework" / "skills" / "asd-ste100" / "scripts" / "check_writing.py"

GOOD = "# Guide\n\nRun the check before each merge.\n"
LONG = ("# Guide\n\nRun the check on each file in the folder and then record the result "
        "in the log and then send the log to the owner for a review today.\n")
VAGUE = "# Guide\n\nYou may run the check.\n"
QUOTED = '# Guide\n\nDo not write "just" in an instruction.\n'
# The quote has 9 words. Without the quote, each sentence is short.
QUOTE_ENDS = ('# Guide\n\nAsk: "Do you want to install it, or should I?" '
              'After the owner answers, give the report.\n')
LONG_QUOTE = ('# Guide\n\nWrite the label "Ready for the review by the security team and the owner today" '
              'on the issue.\n')
BRACKET_ENDS = "# Guide\n\nRun the check on each file (the script finds them.) Then send the result to the owner.\n"
LONG_BULLET = ("# Guide\n\n- Run the check on each file in the folder and record each result in the log "
               "for the owner and the team\n")
LIST_TEXT = ("# Guide\n\n1. Run the check.\n\n    Run the check on each file in the folder and then record "
             "the result in the log and then send the log to the owner for a review today.\n")
LIST_CODE = ("# Guide\n\n1. Run this command:\n\n       just run the check on each file in the folder and then record "
             "the result in the log and then send the log to the owner\n")
CODE_BLOCK = ("# Guide\n\nRun the check.\n\n    run the check on each file in the folder and then record "
              "the result in the log and then send the log to the owner\n")


class CheckWritingTest(unittest.TestCase):
    """Each test writes one Markdown file and runs the checker on that Markdown file."""

    def setUp(self) -> None:
        self.folder = tempfile.TemporaryDirectory()
        self.root = Path(self.folder.name)

    def tearDown(self) -> None:
        self.folder.cleanup()

    # Write one file, run the checker, and return the exit code and the output.
    def run_check(self, text: str, *options: str) -> tuple[int, str]:
        path = self.root / "doc.md"
        path.write_text(text, encoding="utf-8")
        result = subprocess.run([sys.executable, "-I", str(SCRIPT), *options, str(path)],
                                capture_output=True, text=True, check=False)
        return result.returncode, result.stdout + result.stderr

    def test_short_sentence_passes(self) -> None:
        code, output = self.run_check(GOOD)
        self.assertEqual(code, 0, output)
        self.assertIn("0 failures; 0 warnings", output)

    def test_long_sentence_fails_in_controlled_profile(self) -> None:
        code, output = self.run_check(LONG)
        self.assertEqual(code, 1, output)
        self.assertIn("29 words (limit 25)", output)

    def test_long_sentence_is_a_warning_in_general_profile(self) -> None:
        code, output = self.run_check(LONG, "--profile", "general")
        self.assertEqual(code, 0, output)
        self.assertIn("WARN", output)

    def test_vague_word_is_reported(self) -> None:
        _, output = self.run_check(VAGUE)
        self.assertIn('vague word "may"', output)

    def test_may_in_a_date_is_not_a_vague_word(self) -> None:
        _, output = self.run_check("# Guide\n\nThe review is on May 28, 2026. Keep the results in May.\n")
        self.assertNotIn('vague word "May"', output)

    def test_may_as_a_verb_still_warns_at_the_start_of_a_sentence(self) -> None:
        _, output = self.run_check("# Guide\n\nMay the owner run the check?\n")
        self.assertIn('vague word "May"', output)

    def test_quoted_example_is_not_reported(self) -> None:
        code, output = self.run_check(QUOTED)
        self.assertEqual(code, 0, output)
        self.assertNotIn("vague word", output)

    def test_prompt_is_not_vague_but_promptly_is(self) -> None:
        _, output = self.run_check("# Guide\n\nNever prompt when input is not a terminal. Reply promptly.\n")
        self.assertIn('vague word "promptly"', output)
        self.assertNotIn('vague word "prompt"', output)

    def test_quote_that_ends_a_sentence_ends_the_sentence(self) -> None:
        code, output = self.run_check(QUOTE_ENDS)
        self.assertEqual(code, 0, output)

    def test_quoted_words_are_not_counted(self) -> None:
        code, output = self.run_check(LONG_QUOTE)
        self.assertEqual(code, 0, output)

    def test_bracket_that_ends_a_sentence_ends_the_sentence(self) -> None:
        code, output = self.run_check(BRACKET_ENDS)
        self.assertEqual(code, 0, output)

    def test_long_bullet_with_no_period_fails(self) -> None:
        code, output = self.run_check(LONG_BULLET)
        self.assertEqual(code, 1, output)
        self.assertIn("22 words (limit 20)", output)

    def test_indented_text_in_a_list_is_checked(self) -> None:
        code, output = self.run_check(LIST_TEXT)
        self.assertEqual(code, 1, output)
        self.assertIn("doc.md:5:", output)

    def test_code_block_in_a_list_item_is_not_checked(self) -> None:
        code, output = self.run_check(LIST_CODE)
        self.assertEqual(code, 0, output)
        self.assertIn("0 failures; 0 warnings", output)

    def test_indented_code_block_is_not_checked(self) -> None:
        code, output = self.run_check(CODE_BLOCK)
        self.assertEqual(code, 0, output)

    def test_agent_profile_allows_30_words(self) -> None:
        # LONG has 29 words: it fails the controlled profile and passes the agent profile.
        code, output = self.run_check(LONG, "--profile", "agent")
        self.assertEqual(code, 0, output)
        self.assertIn("WRITING CHECK (agent)", output)
        step = "# Task\n\n1. " + " ".join(["word"] * 30) + ".\n"
        self.assertEqual(self.run_check(step, "--profile", "agent")[0], 0)
        self.assertEqual(self.run_check(step, "--profile", "controlled")[0], 1)

    def test_agent_profile_fails_more_than_30_words(self) -> None:
        code, output = self.run_check("# Task\n\n" + " ".join(["word"] * 31) + ".\n", "--profile", "agent")
        self.assertEqual(code, 1, output)
        self.assertIn("31 words (limit 30)", output)

    def test_agent_profile_does_not_count_code_or_tags(self) -> None:
        line = ("# Task\n\n- `app/Audit/FieldChangeRecorder.php` (new): add `record(Model $model, array $before, User $user): int` "
                "and return the number of rows that the call inserts for the changed audited columns of the task "
                "model. [src: JAMES-004-R01, JAMES-004-R02, new] [security]\n")
        code, output = self.run_check(line, "--profile", "agent")
        self.assertEqual(code, 0, output)
        self.assertEqual(self.run_check(line, "--profile", "controlled")[0], 1)

    def test_agent_profile_ends_a_sentence_before_code(self) -> None:
        text = "# Task\n\n" + " ".join(["word"] * 20) + ". `check_tasks.py` " + " ".join(["word"] * 20) + ".\n"
        self.assertEqual(self.run_check(text, "--profile", "agent")[0], 0)

    def test_agent_profile_keeps_the_other_checks(self) -> None:
        code, output = self.run_check(VAGUE, "--profile", "agent")
        self.assertIn("vague word", output)
        code, output = self.run_check("# Task\n\nRun the check \u2014 then stop.\n", "--profile", "agent")
        self.assertEqual(code, 1)
        self.assertIn("em dash", output)
        code, output = self.run_check("# Task\n\n### Skipped\n", "--profile", "agent")
        self.assertEqual(code, 1)
        self.assertIn("heading level skips", output)

    def test_controlled_profile_still_counts_code_as_one_word(self) -> None:
        text = "# Guide\n\n" + " ".join(["word"] * 24) + " `a` `b`.\n"
        self.assertEqual(self.run_check(text)[0], 1)

    def test_no_files_is_exit_2(self) -> None:
        result = subprocess.run([sys.executable, "-I", str(SCRIPT), str(self.root / "missing")],
                                capture_output=True, text=True, check=False)
        self.assertEqual(result.returncode, 2, result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()

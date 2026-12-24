# CI for agent work

**Goal:** the checks run on each change, and a failed check stops the merge.

CI is the owner's choice. Without CI, the agents run the checks locally and record them in the hand-back.

## Choose the checks

Run each check that the change affects. Use the commands from the skills and from `AGENTS.md`.

| Check | Run when |
| --- | --- |
| Unit and acceptance tests | Each change |
| Lint, format, and type checks | Each code change |
| Diff checks, with the `code-review` skill's `scripts/check_diff.py --base <base branch>` | Each pull request |
| Framework folder use, with the `code-review` skill's `scripts/check_framework_use.py` | Each pull request, when Git tracks the framework files. Else locally before a release |
| Secret scan. A required check. A found secret stops the merge, with no exception. See "The secret scan" below | Each change |
| Security tests | Each change |
| Dependency review, with the `dependencies` skill | A dependency or a workflow file changes |
| Performance checks | The task says "Measure" for performance |
| Repository documents | Each change. The `docs-repository` checker. |
| Feature and task documents | A document in `docs/milestones/` changes |
| AI review, with the `ci` skill's `references/ai-review.md` | Each pull request, when the owner selected an AI reviewer |

## The secret scan

Use these commands, locally and in CI. The scanned code cannot turn off the scan. The commands ignore `gitleaks:allow` comments, and use a config file outside the project. Gitleaks also reads `.gitleaksignore` in the project, so the commands fail when the project has that file or a `.gitleaks.toml`. `--text` shows each file as text, also when `.gitattributes` marks it as binary.
Run the commands as a script, such as `sh secret-scan.sh`, not in an open terminal: `exit 1` closes the terminal.

```sh
if find . -path ./.git -prune -o \( -iname .gitleaksignore -o -iname .gitleaks.toml \) -print | grep -q .; then
    echo "Remove .gitleaksignore and .gitleaks.toml. Nobody can turn off the secret scan." >&2; exit 1
fi
scan=$(mktemp -d) && mkdir "$scan/ignore" && printf '[extend]\nuseDefault = true\n' > "$scan/gitleaks.toml"
gitleaks git --redact --ignore-gitleaks-allow --config "$scan/gitleaks.toml" \
  --gitleaks-ignore-path "$scan/ignore" --log-opts="--text <base branch>..HEAD" .
```

## Read the results

1. A skipped, cancelled, or empty check is not a pass. Treat it as NOT RUN.
2. A check that passed on a retry is flaky. Record it as a defect.
3. A result counts only for the commit that it tested.
4. Read the log of each failed check. Do not report a failure from its name only.
5. Read each AI review finding before the merge, also when the AI review check passed. Give each finding to the `developer` agent, or reply with the reason that it is wrong.
6. An AI review in CI does not replace the `reviewer` agent. A separate `reviewer` agent still reviews each change at merge.

## Set up CI

Use the `ci` skill to add or change a CI workflow. When the project has no `ci` skill, ask the owner before you add CI.

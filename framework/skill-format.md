# Skill format

**Goal:** each skill has the same shape, so agents find what they need and a project gets only the skills it uses.

## Folder

```text
framework/skills/<name>/
    SKILL.md     Required. Frontmatter with name and description, then the rules an agent always needs.
    references/  Optional. Details that an agent reads only for one task.
    assets/      Optional. Files that a project copies, such as templates and config files.
    scripts/     Optional. Checkers and helpers that an agent runs.
    tools.json   Optional. The tools that a project needs for this skill.
```

## SKILL.md

1. Start with frontmatter: `name` is the folder name, and `description` says what the skill covers and when to use it.
   Then add `license: MIT` and the `metadata` block with `author`, `copyright`, `source`, and `notice`. Copy the block from an existing skill.
2. Keep the body short. Put details in `references/` and link to them from a table.
3. Write with the `asd-ste100` skill.

## Standard reference names

Use these names, so the review skills find the files in each technology skill:

| File | Contents | Read by |
| --- | --- | --- |
| `references/review.md` | Code review checks | `code-review` |
| `references/security.md` | Security rules, with a "Security review checks" section | `code-review`, `security-review` |
| `references/testing.md` | Test tools and test rules | The developer and QA |
| `references/coding-style.md` | Formatting and naming | The developer and `code-review` |

## Checks and author rules

Each check in a `review.md` file, a QA or SEC template, or a checker script must match a rule that the author reads before writing.
Put the rule in `SKILL.md` or in a reference that `SKILL.md` links for the writing task.
When you add a review check, add or update its author rule in the same change.

Mechanical first: write each rule for a document so that a script can check it, when the format allows. Use exact headings, IDs at the start of a line, fixed field lines, closed lists of values, ISO dates, and "None." for an empty section.
In a document reference, mark each rule **(script)** or **(reviewer)**. Keep the reviewer rules few, with yes or no answers. Reviewers check them only when a document changes to Approved, and only the changed or flagged items.

## tools.json

List each tool that the skill needs. The `preflight` skill's script reads this file at setup and before work.
When a project selects a skill, its tools come with it.

```json
{
    "tools": [
        {
            "name": "Gitleaks",
            "purpose": "Finds passwords, keys, and tokens in the code and the Git history.",
            "level": "required",
            "platforms": ["macos", "windows", "linux"],
            "when": "Optional. The condition that makes the tool apply, such as: The project has package.json.",
            "check": "gitleaks version",
            "install": "brew install gitleaks",
            "docs": "https://github.com/gitleaks/gitleaks",
            "setup": "Optional. A reference file with setup steps, such as references/tools/zap.md."
        }
    ]
}
```

| Field | Rule |
| --- | --- |
| `level` | `required`: a check cannot pass without it. `recommended`: use it when the project can. `manual`: a person does it, and no command can check it. |
| `check` | A shell command that exits 0 when the tool is ready. Never a sentence. Use `null` and the `manual` level for a tool that a person checks. The command must not change the project or install anything. The preflight script sets `npm_config_yes=false` and `UV_NO_SYNC=1`, so `npx` and `uv run` do not install packages. |
| `platforms` | Optional. The systems that need the tool: `macos`, `windows`, `linux`. Leave it out when each system needs the tool. On another system, preflight reports `OTHER SYSTEM` and does not fail. |
| `install` | The install command, or a short instruction. Agents show it to the project owner. They do not run it without approval. |

`check` and `install` can be one string, or an object with one value for each system: `{"macos": "...", "windows": "..."}`.
A project lists its own extra tools in `.agents/tools.json`, in the same format.
| `docs` | The official project site. Do not link to a blog or a copy. |

Choose tools that are free, open source or from the platform owner, maintained, and widely used.
Names of classes, tokens, and files in skill examples are suggestions. Each skill says so, and tells the project to record and follow its own convention.

Two skills can list the same tool, such as Prettier. Setup lists it once, by name.

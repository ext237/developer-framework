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

## tools.json

List each tool that the skill needs. The setup script and the review skills read this file.
When a project selects a skill, its tools come with it.

```json
{
    "tools": [
        {
            "name": "Gitleaks",
            "purpose": "Finds passwords, keys, and tokens in the code and the Git history.",
            "level": "required",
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
| `check` | A command that exits 0 when the tool is ready. Use `null` for a manual tool. The command must not change the project. |
| `install` | The install command for macOS, or a short instruction. Agents show it to the project owner. They do not run it without approval. |
| `docs` | The official project site. Do not link to a blog or a copy. |

Choose tools that are free, open source or from the platform owner, maintained, and widely used.
Names of classes, tokens, and files in skill examples are suggestions. Each skill says so, and tells the project to record and follow its own convention.

Two skills can list the same tool, such as Prettier. Setup lists it once, by name.

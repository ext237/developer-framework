# File Organization and Naming Standard

**Scope:** All project files, source code, tests, assets, data, logs, and generated output.

## 1. Decide where each file belongs

1. Inspect the current repository tree before creating a file or directory.
2. Identify the application's runtime, build system, package manager, and deployment model.
3. Apply the native layout in the relevant `docs/technologies/` guide.
4. Preserve any approved layout that is compatible with the native toolchain.
5. Choose one existing owner for each file's responsibility.
6. Add a new directory only when no suitable owner exists.
7. Record the intended path and responsibility before creating a new directory.
8. Obtain human approval before changing a published path or established layout.
9. Never reorganize unrelated files during a small assigned task.
10. Do not create a directory as a placeholder for possible future work.

A platform-specific convention takes precedence over a generic example in this document.
An approved project directory map takes precedence over an optional example.
Do not change a required native directory or executable name to match a generic rule.

## 2. Canonical owners and directory names

Use each applicable directory for one purpose. Do not create it until its first file is needed.

| Path or owner | Content | Do not put here |
| --- | --- | --- |
| `src/` | Application and library source code | Generated builds, logs, uploads |
| `tests/` | Automated tests and safe test fixtures | Production secrets or live user data |
| `docs/` | Human-readable project and technical documents | Application business logic |
| `scripts/` | Development, maintenance, and build scripts | Production entry points |
| `bin/` | Published command-line entry points, when applicable | Reusable business logic |
| `config/` | Checked-in non-secret application configuration | Live secrets or writable state |
| `database/migrations/` | Ordered database changes, unless the platform requires another path | Editable live data |
| `public/` | Approved browser-served files for applicable web projects | Private keys, logs, hidden server files |
| `public/assets/` | Browser-served static files in web projects without a platform asset owner | User uploads or server secrets |
| `src/assets/` | Source assets imported by a browser build tool | Generated build output |
| `dist/` or `build/` | Generated output as required by the selected build tool | Hand-edited source files |

These are optional roles, not a list of required directories.
A project can use a different native owner, such as Laravel's `resources/` and `storage/`.
Do not introduce a second owner for a role that already has an approved location.

## 3. Images, fonts, and other static files

1. Use one asset owner for each delivery method.
2. For a basic web project, use `public/assets/images/` for browser-served images.
3. Use `public/assets/fonts/` for approved local font files in that same project.
4. Use `public/assets/styles/` and `public/assets/scripts/` for directly served source files.
5. Use `src/assets/` for files imported and built by a JavaScript bundler.
6. Keep assets near their owning package when the platform requires that layout.
7. Use `Assets.xcassets` for applicable Apple application assets.
8. Use the generated `Assets/` folder for a WinUI application when present.
9. Do not create parallel `img/`, `images/`, `pictures/`, and `media/` directories.
10. Do not copy one file to several directories to work around an incorrect import path.
11. Keep user uploads separate from versioned static assets and outside public access by default.
12. Name an asset for its purpose, not its creation date or an arbitrary version number.

Separate imported and directly served assets only when both delivery methods exist.
Do not move existing native assets to a new generic directory.

## 4. Source-code placement

1. Place code with the feature or domain that owns its behavior.
2. Keep entry points small. Move reusable logic into the established code owner.
3. Keep presentation separate from server authorization and domain rules.
4. Keep HTTP handlers separate from data storage and business rules.
5. Put code shared by multiple features in one approved shared owner.
6. Do not create `common/`, `helpers/`, `utils/`, and `shared/` as competing catch-all folders.
7. Keep public interfaces separate from private implementation where the platform requires it.
8. Match import paths, module names, namespaces, and package names to their actual files.
9. Create one test owner for each source module or feature.
10. Remove an obsolete duplicate only in an approved migration with regression tests.

## 5. File and directory names

1. Use the exact spelling and case expected by the active language or native build tool.
2. Use `lowercase-kebab-case` for generic directory names and web asset filenames.
3. Use `PascalCase` for Swift and C# types and their matching source filenames.
4. Use `PascalCase.php` for PSR-4 PHP class files and matching namespace segments.
5. Use `snake_case.py` for Python modules and `test_*.py` for Python tests.
6. Use `PascalCase.tsx` for React components and `lowercase-kebab-case` for other web files.
7. Use PowerShell's approved `Verb-Noun.ps1` naming for command scripts.
8. Keep required toolchain filenames unchanged, such as `Package.swift` and `pyproject.toml`.
9. Do not use spaces, ambiguous abbreviations, or names such as `final2`, `new`, or `temp`.
10. Check case-insensitive filename collisions before committing cross-platform source.
11. Keep a stable extension for each source type and avoid multiple equivalent copies.
12. Use a rename with import and test updates instead of adding a replacement copy.

When two technologies share a file, follow the naming rule of the tool that loads it.
Examples and native filenames in a technology guide override generic case rules.

## 6. Logs, writable files, and secrets

1. Never write runtime logs to a web-served directory.
2. Never commit real runtime logs, caches, uploads, or local credentials.
3. Send logs to stdout or stderr for services that use a managed log collector.
4. Use the platform's existing log facility when it defines one.
5. Use Laravel's `storage/logs/` when its selected log channel writes files.
6. Use an OS application-data or state directory for local desktop and CLI logs.
7. Use Apple unified logging when suitable; do not invent a repository `logs/` directory.
8. Use Windows application-data or approved system event logging when suitable.
9. Use the XDG state directory for persistent Unix user logs when applicable.
10. Create an approved private log directory only when no platform destination exists.
11. Set retention, rotation, permissions, and redaction rules before writing files.
12. Put fixtures with no production data under the applicable `tests/` owner.
13. Keep secrets in the approved secret store, not a tracked `config/` file.
14. Keep writable files outside published package and application source trees.

Follow `docs/standards/LOGGING.md` and `docs/standards/SECURITY.md` for record protection.

## 7. Generated files and migrations

1. Identify generated directories in the selected build system.
2. Do not hand-edit generated code, compiled assets, or dependency directories.
3. Put temporary test results in a disposable directory excluded from version control.
4. Check migration ordering and naming in the selected database guide.
5. Do not rewrite an applied database migration. Add a new approved migration.
6. Keep schema definitions in one approved location and avoid duplicate sources of truth.
7. Store reproducible fixtures with the tests that own them.
8. Apply the project's retention and backup policy to writable state.

## 8. Review before adding a path

1. Find existing directories with the same responsibility.
2. Check the proposed name against this standard and the selected technology guides.
3. Identify which source file, test, and import will use the new path.
4. Check for case collisions and synonyms such as `img/` versus `images/`.
5. Confirm that the location cannot expose private data through the web server.
6. Check that logs and runtime files are excluded from version control.
7. Run `python3 tools/check_project_layout.py` from the project root.
8. Fix blocking findings and review warnings before acceptance.
9. Record a project-specific exception only with human approval.
10. Include the approved path and reason in the task completion record.

The layout checker detects selected filesystem risks. It does not prove native layout compliance.
An independent reviewer must verify placement against the active technology guides.
If a required native layout check cannot run, mark the result NOT VERIFIED.

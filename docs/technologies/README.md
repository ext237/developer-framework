# Technology Guide Index

Read each guide that applies to the assigned code, tests, or interfaces.
Technology guides add specific rules to the shared standards in `docs/standards/`.

| Guide | Applies to |
| --- | --- |
| `HTML.md` | Semantic HTML, forms, and template security |
| `CSS.md` | Styling, grid layout, tokens, and responsive CSS |
| `PHP.md` | PHP source code and tests |
| `LARAVEL.md` | Laravel applications; also read `PHP.md` |
| `JAVASCRIPT.md` | JavaScript in browsers, services, and command-line tools |
| `TYPESCRIPT.md` | TypeScript source code and tests; also read `JAVASCRIPT.md` for browser delivery |
| `REACT.md` | React user interfaces; also read `TYPESCRIPT.md` |
| `PYTHON.md` | Python source code and tests |
| `SQL.md` | Relational database queries and migrations |
| `API.md` | HTTP APIs and clients |
| `CLI.md` | Command-line programs and background jobs |
| `SWIFT.md` | Swift code for Apple apps, packages, and commands |
| `SWIFTUI.md` | SwiftUI interface layout, state, and accessibility; also read `SWIFT.md` |
| `IOS.md` | iOS and iPadOS applications; also read `SWIFT.md` and applicable UI guides |
| `MACOS.md` | macOS applications and helpers; also read the selected language and UI guides |
| `CSHARP_DOTNET.md` | C# and .NET applications, services, and commands |
| `WINDOWS.md` | Windows desktop applications; also read the selected language guide |
| `SHELL.md` | POSIX shell, Bash, and Zsh scripts; also read `CLI.md` |
| `POWERSHELL.md` | PowerShell scripts and modules; also read `CLI.md` |

Read several guides when a task crosses technology boundaries.
Do not apply an unrelated guide to a task.
Approved project requirements control business behavior and runtime compatibility.


## Source size and complexity checks

Run `python3 tools/check_code_structure.py <changed-source-paths>` on changed code.
The command checks PHP, Python, JavaScript, and TypeScript function bodies.
Swift, C#, shell, PowerShell, and platform UI files require their approved native checks.
JavaScript and TypeScript analysis requires the approved TypeScript parser.
Do not install a new parser without the human project manager's approval.
The command marks unhandled source types for separate review.
A missing checker is NOT VERIFIED, not PASS.
The independent reviewer must assess cohesion, nesting, duplicate logic, and code ownership.

## File layout requirements

Read the file ownership rules in `docs/standards/CODING.md` before placing files.
Every technology guide has two file-placement sections:

- **Platform and toolchain rules:** Follow required names, paths, and file formats.
- **Project conventions:** Use these names when the toolchain permits a choice.

For every new file, identify its owner, full path, and applicable naming rule.
Preserve approved paths in an existing project when they meet native requirements.
Check imports, routes, build metadata, and public contracts before a file move.
Do not add competing asset directories or generic utility folders.
Run `python3 tools/check_project_layout.py` after changing the file tree.
Review the native filenames manually. The generic checker cannot verify them.

## Source naming and formatting

Every technology guide identifies native identifier rules and project conventions.
Read `docs/standards/CODING.md` for the shared style acceptance rules.
Use `.editorconfig` for indentation and `.prettierrc.json` for supported web formats.
Use approved native formatter settings for braces, quotes, and line wrapping.
Run the language formatter and naming linter in check mode before review.
Keep framework and generated symbol names unchanged without approved migration.
Do not use style preferences from a previous agent session.
A formatter pass does not prove that a name describes the correct behavior.

---
name: javascript
description: JavaScript and TypeScript standards for browser code, Node.js tools, security, design, performance, formatting, and testing. Use when writing, changing, reviewing, or testing any .js, .mjs, .cjs, .ts, or .tsx file, including JavaScript inside a framework such as WordPress.
license: MIT
metadata:
  author: "Joe Lippeatt"
  copyright: "Copyright (c) 2026 Joe Lippeatt"
  source: "https://github.com/ext237/developer-framework"
  notice: "Keep the license and copyright notice in each copy of this skill."
---

# JavaScript and TypeScript

These rules apply to all JavaScript and TypeScript.
A framework skill (such as `wordpress`) can replace a formatting or file-layout rule for the files that framework owns.
The framework skill names each replacement in its own table. Security, design, and testing rules here always apply.

## Always apply

1. Treat each value from the network, the URL, storage, a form, or a message event as untrusted. Validate it before use.
2. Keep authorization and business decisions on the server. A hidden or disabled control is not a permission check.
3. Insert text with `textContent`. Do not put untrusted values into `innerHTML`, `outerHTML`, or `insertAdjacentHTML()`.
4. Never use `eval()`, `new Function()`, or a string argument to `setTimeout()`.
5. Never put a secret, a token, or private data into client code, a source map, or browser storage.
6. Use `const`. Use `let` only for a value that changes. Do not use `var`.
7. Use `===` and `!==`.
8. Use ES modules for new code.
9. Handle each request result: loading, success, validation error, denied, conflict, and network failure.
10. Shape functions by what they do: follow the `code-design` skill. Security-sensitive logic always gets its own named function.
11. Run the formatter, the linter, and the type check before you hand in a change.
12. Do not add a package without human approval. Use the platform API when it does the job.

For TypeScript, also turn on `strict` and use `unknown`, not `any`, for data that is not validated yet.

## Read more only when needed

| When the task involves | Read |
| --- | --- |
| DOM, events, script loading, requests, page state, client caches | [references/browser.md](references/browser.md) |
| XSS, messages, storage, third-party scripts, Node.js files and processes | [references/security.md](references/security.md) |
| Modules, function boundaries, errors, async code | [references/design.md](references/design.md) |
| TypeScript settings, types, and runtime validation | [references/typescript.md](references/typescript.md) |
| Bundle size, main-thread work, measuring speed | [references/performance.md](references/performance.md) |
| Naming, formatting, comments, file layout | [references/coding-style.md](references/coding-style.md) |
| Writing or running tests | [references/testing.md](references/testing.md) |
| Reviewing a change | [references/review.md](references/review.md) and [references/security.md](references/security.md) |

Browser tests with Playwright are in the `web-testing` skill.

If the project has Modern Web Guidance, use the `html` skill's `references/modern-web-guidance.md` for browser code.
If a guide and a rule in this skill disagree about how to build a browser feature, follow the guide. A guide does not change a control.

## Check the code

Run these commands in the project folder, on the files that you created or changed, before you hand back the work:

```sh
npx prettier --check <changed-files>
npx eslint <changed-files>
```

Fix each failure in those files. Use `--write` with Prettier and `--fix` with ESLint to correct the simple failures.
The ESLint settings in [assets/eslint.config.mjs](assets/eslint.config.mjs) also flag long functions, many branches, and deep nesting for a structure review. The `code-design` skill tells you how to resolve a flag.

## Tools in this skill

- [tools.json](tools.json): the tools that a JavaScript project needs, with check and install commands. Run each `check` before a review or a test run.

## Project files to copy

- [assets/eslint.config.mjs](assets/eslint.config.mjs): ESLint rules for browser modules
- [assets/.prettierrc.json](assets/.prettierrc.json): formatter settings
- [assets/tsconfig.json](assets/tsconfig.json): strict TypeScript settings
- [assets/.editorconfig](assets/.editorconfig): four-space indentation for JavaScript, TypeScript, CSS, HTML, and JSON

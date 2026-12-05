---
name: php
description: PHP language standards for secure code, types, design, errors, logging, performance, testing, and PSR formatting. Use when writing, changing, reviewing, or testing any PHP code, including PHP inside a framework such as WordPress or Laravel.
license: MIT
metadata:
  author: "Joe Lippeatt"
  copyright: "Copyright (c) 2026 Joe Lippeatt"
  source: "https://github.com/ext237/developer-framework"
  notice: "Keep the license and copyright notice in each copy of this skill."
---

# PHP

These rules apply to all PHP code.
A framework skill (such as `wordpress` or `laravel`) can override a rule for the files that framework owns.
The framework skill names each override. Apply the override there, and these rules everywhere else.
Do not report an overridden rule as a defect in a framework-owned file.

Overrides normally cover only formatting, naming, file layout, `strict_types`, and logging.
Security, design, error handling, performance, and testing rules here always apply.

## Always apply

1. Validate every external value at the trust boundary: request data, files, environment, remote responses, and stored data at output.
2. Derive the acting user from trusted server context. Authorize each protected read and write before touching data.
3. Use prepared statements or the project's query layer. Never build SQL by string concatenation with input.
4. Encode output for its destination: HTML, attributes, URLs, JavaScript, JSON.
5. Never use `eval()`, `create_function()`, `extract()`, backtick shell execution, `goto`, or the `@` error suppression operator.
6. Never `unserialize()` untrusted data. Use JSON or arrays.
7. Never put credentials in source files, logs, or error messages.
8. Give every parameter and return value a native type when PHP supports it, unless a framework override says otherwise.
9. Shape functions by what they do, not by line count: follow the `code-design` skill. Security-sensitive logic always gets its own named function.
10. Use the project's formatter and static analyzer in check mode before handing in a change.
11. Use Composer for dependencies. Do not add a package without human approval.

## Read more only when needed

| When the task involves | Read |
| --- | --- |
| Input handling, authorization, output encoding, forms, sessions, files, shell, local services | [references/security.md](references/security.md) |
| Types, classes, request objects, control flow, structure check | [references/design.md](references/design.md) |
| Exceptions, error responses, logging | [references/errors.md](references/errors.md) |
| HTML rendering, templates, partial-update endpoints, caching of responses | [references/web.md](references/web.md) |
| Loops over data, database access patterns, memory, measuring speed | [references/performance.md](references/performance.md) |
| Naming, PSR formatting, PHPDoc, file layout, running the formatter | [references/coding-style.md](references/coding-style.md) |
| Writing or running tests | [references/testing.md](references/testing.md) |
| Reviewing a PHP change | [references/review.md](references/review.md) and [references/security.md](references/security.md) |

## Tools in this skill

- [tools.json](tools.json): the tools that a PHP project needs, with check and install commands. Run each `check` before a review or a test run.
- [scripts/check_php_structure.php](scripts/check_php_structure.php): flags long, highly branched, or deeply nested functions for a structure review (see the `code-design` skill). Run `php .agents/skills/php/scripts/check_php_structure.php <changed-php-paths>`. Exit 1 means unresolved review items. Needs PHP 8 or later on the machine that runs it. Run it on the files that you created or changed, before you hand back the work.

## Project files to copy

For standalone PHP projects (not WordPress or Laravel):

- [assets/phpcs.xml.dist](assets/phpcs.xml.dist): PSR-12 ruleset for PHP_CodeSniffer
- [assets/.editorconfig](assets/.editorconfig): four-space indentation

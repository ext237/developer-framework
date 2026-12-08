---
name: laravel
description: Laravel application standards for structure, routes, requests, policies, Eloquent, migrations, queues, Blade views, security, Pint formatting, and testing. Use when creating, changing, reviewing, or testing a Laravel application or package.
license: MIT
metadata:
  author: "Joe Lippeatt"
  copyright: "Copyright (c) 2026 Joe Lippeatt"
  source: "https://github.com/ext237/developer-framework"
  notice: "Keep the license and copyright notice in each copy of this skill."
---

# Laravel

Use this skill together with the `php` skill. The `php` skill holds the language rules: security principles, types, design, errors, performance, and testing.
This skill adds only the Laravel APIs for those rules, and the changes listed in [What these rules replace](#what-these-rules-replace).
The `sql` skill applies to migrations and raw queries. The `html`, `css`, and `javascript` skills apply to Blade views and front-end files.

## Always apply

1. Record the Laravel and PHP versions in `composer.json`. Use a supported Laravel release. Read the installed version in `composer.lock` before you use an API.
2. Keep controllers thin: map the request to a service or an action, and the result to a response.
3. Validate each request with a form request class or `$request->validate()`. Use only `validated()` data.
4. Authorize each protected action with a policy or a gate: `$this->authorize()`, `Gate::authorize()`, or the `can` middleware.
5. List the fillable fields on each model with `$fillable`. Do not use `$guarded = []`. Mass assignment rules are not authorization.
6. Use Eloquent, the query builder, or bindings in `DB::select()`. Never put input into `DB::raw()` or `whereRaw()` without bindings.
7. Escape output in Blade with `{{ }}`. Use `{!! !!}` only for HTML that the application made safe.
8. Keep `APP_DEBUG=false` outside local development. Keep secrets in `.env`, never in Git.
9. Put schema changes in migrations. Never change a migration that has run in production.
10. Run Pint, Larastan, and the tests before you hand in a change.
11. Do not add a Composer package without human approval.
12. When the project has Laravel Boost, use its documents and skills for the installed versions. They come before the APIs that you remember. Do not install Boost without the owner's approval.

## What these rules replace

| `php` skill rule | Laravel rule | Reason |
| --- | --- | --- |
| PSR-12 with PHP_CodeSniffer | Laravel Pint with the `laravel` preset | Framework standard |
| PSR-4 classes in `src/` | Classes in `app/`, by Laravel's folder names | Framework layout |
| PHPStan | Larastan, the PHPStan extension for Laravel | It understands facades and Eloquent |
| PHPUnit | Pest or PHPUnit, as the project's starter kit chose | Framework default |
| A PSR-3 logger passed in | The `Log` facade or an injected `LoggerInterface` | Framework logging |

## Read more only when needed

| When the task involves | Read |
| --- | --- |
| Routes, controllers, requests, services, actions, events, file layout | [references/structure.md](references/structure.md) |
| Authentication, policies, CSRF, mass assignment, hosts, uploads, debug settings | [references/security.md](references/security.md) |
| Eloquent, queries, N+1, transactions, migrations, queues, jobs, caching | [references/data.md](references/data.md) |
| Names, Pint, PHPDoc | [references/coding-style.md](references/coding-style.md) |
| Writing or running tests | [references/testing.md](references/testing.md) |
| Reviewing a Laravel change | [references/review.md](references/review.md) and [references/security.md](references/security.md) |

## Tools

- [tools.json](tools.json): Laravel Pint, Larastan, and Pest. The `php` skill lists Composer and PHPUnit.

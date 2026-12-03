# Coding style

**Goal:** all JavaScript in a project looks the same, so a reader sees the logic, not the formatting.

The formatter and the linter apply these rules. Do not format by hand.

## Formatting

1. Use Prettier with [../assets/.prettierrc.json](../assets/.prettierrc.json): four spaces, double quotes, semicolons, trailing commas, 100 columns.
2. Use ESLint with [../assets/eslint.config.mjs](../assets/eslint.config.mjs).
3. Run `npx prettier --check .` and `npx eslint .` before a hand-in. Use `--write` and `--fix` to correct.
4. Do not disable a lint rule for a whole file. Disable it for one line, with a comment that says why.

## Names

| Item | Form | Example |
| --- | --- | --- |
| Function, variable, parameter, property | `camelCase` | `loadInvoices` |
| Class, type, interface | `PascalCase` | `InvoiceTable` |
| Fixed setting shared across modules | `UPPER_SNAKE_CASE` | `MAX_PAGE_SIZE` |
| Boolean | Name the true state | `isLoaded`, `hasAccess`, `canEdit` |
| Event handler | `handle` + event or action | `handleExportClick` |
| File | lowercase with hyphens | `invoice-table.js` |
| Component file (React) | `PascalCase` | `InvoiceTable.tsx` |
| Test file | Source name + `.test` | `invoice-table.test.js` |

Do not rename a public JSON field, an export, or an event name without a migration.

## Comments

1. Give each exported function a JSDoc or TSDoc comment. Say what it does and what it returns.
2. Do not repeat types that TypeScript already shows.
3. Write comments with the `asd-ste100` skill's `references/comments.md`.

## Files

1. Put source code in `src/`, unless the framework uses another folder.
2. Put feature code in `src/features/<feature>/` when the project has more than a few features.
3. Put tests beside the source file, or in `tests/`. Follow the project's choice.
4. Keep shared code in one place, such as `src/shared/`. Follow the `code-design` skill for shared files.
5. Put build output in `dist/` or `build/`. Add it and `node_modules/` to `.gitignore`.
6. Commit `package.json` and the lockfile.

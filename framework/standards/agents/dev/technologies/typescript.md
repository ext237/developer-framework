# TypeScript Code Standard

**Use when:** The project includes TypeScript in a browser, server, or tool.

## Compiler and package controls

1. Record the approved TypeScript and runtime versions in the project configuration.
2. Set `strict` to `true` in `tsconfig.json`.
3. Enable `noUncheckedIndexedAccess` and `exactOptionalPropertyTypes` for new projects.
4. Enable type-aware lint rules and a consistent formatter.
5. Commit the package lockfile. Use a reviewed dependency installation command.
6. Do not replace strict compiler settings with broad exclusions to make a build pass.
7. Limit `any` to an approved, documented interoperability boundary.
8. Use `unknown` for data that has not passed validation.

## Names, types, and comments

| Element | Required form | Example |
| --- | --- | --- |
| Class, interface, type | Descriptive `PascalCase` | `InvoiceSummary` |
| Function and variable | Descriptive `camelCase` | `readInvoiceStatus` |
| Compile-time constant | `UPPER_SNAKE_CASE` when stable | `MAX_PAGE_SIZE` |
| Boolean | Name its true state | `isRequestAuthorized` |
| Discriminated union | Named result variant | `kind: 'not_found'` |

1. Add a useful TSDoc header to each developer-authored named function and method.
2. Add a class header when the class has a nontrivial responsibility.
3. Document effects, authorization assumptions, errors, and unusual input rules.
4. Do not repeat types that already appear in the function signature.
5. Give units clear names, such as `timeoutMs` or `amountCents`.
6. Give optional values explicit meanings. Do not confuse `undefined`, `null`, and empty text.

## Function boundaries

1. Use typed positional parameters for one or two related values.
2. Use a typed options object for three independent options.
3. Use an options object for more than three independent parameters.
4. Use a validated request type for public boundaries with evolving input.
5. Do not hide different operations inside a single boolean-heavy options object.
6. Keep pure calculations separate from network or storage effects.
7. Return explicit result variants when expected failures need distinct handling.

### Type boundary example

```ts
type FindInvoiceOptions = {
  invoiceId: string;
  includeLines?: boolean;
  expectedVersion?: number;
};

/** Reads one invoice after the server checks the actor's access. */
async function findInvoice(
  options: FindInvoiceOptions,
): Promise<InvoiceResult> {
  return invoiceApi.find(options);
}
```

TypeScript types do not validate values received from a network or file.

## Data validation and errors

1. Validate JSON, storage values, and external messages at runtime.
2. Narrow `unknown` before accessing a field.
3. Distinguish expected error results from unexpected programming failures.
4. Never treat a hidden button as authorization.
5. Do not store long-lived credentials in browser-accessible storage without approved security design.
6. Do not put secrets or sensitive content in client logs.
7. Cancel stale requests when the platform supports cancellation.
8. Use safe retry limits and explicit timeout behavior for network operations.
9. Keep output escaping appropriate to the destination context.

## Tests and review

1. Run `tsc --noEmit` under the approved strict settings.
2. Run the approved formatter and type-aware linter.
3. Test pure logic with the approved unit-test runner.
4. Test parsed external input with valid, invalid, missing, and unexpected fields.
5. Test asynchronous success, cancellation, rejection, and timeout paths.
6. Test concurrent updates when a result depends on server versions.
7. Check that user-facing errors do not disclose protected server details.
8. Record test commands, actual results, and the tested commit.
9. Reject unchecked casts, ignored promises, broad suppressions, and unreviewed `any`.

## Browser and service boundary rules

1. Read `html.md` and `css.md` when TypeScript changes browser markup or styling.
2. Do not make client-side form checks the only validation or authorization rule.
3. Treat record identifiers and permission flags from clients as untrusted.
4. Require server authorization for each protected read and write.
5. Keep confidential fields out of outgoing responses and client-side state when access is denied.
6. Authenticate internal HTTP tools with the same approved controls as public services.
7. Validate Host authority and bind local HTTP services to `127.0.0.1`.
8. Test direct record access, modified form fields, and denied responses.

## Performance review

1. Avoid repeated network calls, large module payloads, and blocking main-thread work.
2. Check unnecessary allocations and repeated parsing in frequent code paths.
3. Split client code only when the split improves measured loading or interaction.
4. Measure bundle bytes, request counts, and interaction delay when affected.
5. Keep runtime validation and authorization boundaries during optimization.
6. Record the result in the required performance impact assessment.

Read `javascript.md` for browser script delivery and DOM-specific behavior.

## Browser interaction and cache behavior

1. Prefer native navigation for a full document change or an external destination.
2. Use `fetch` for focused data updates when it avoids unnecessary page reloads.
3. Keep a working submission and error path when JavaScript is unavailable, if required.
4. Do not use a modal as a replacement for every page transition.
5. Preserve focus, URL state, history, and unsaved fields during partial updates.
6. Use `AbortController` to cancel requests whose result is no longer needed.
7. Ignore stale responses when a later request supersedes an earlier one.
8. Bound request retries and prevent duplicate background polling loops.
9. Cache only data with an approved freshness and permission policy.
10. Key protected cache entries by the applicable user and record scope.
11. Invalidate cached data after writes, logout, and permission changes.
12. Do not persist tokens or private records in public browser caches.
13. Use short-lived memory caches by default for sensitive interface state.
14. Do not mistake cached UI data for server authorization.
15. Measure request counts, script execution, memory, and interaction latency.

**Reference:** https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch

## Source structure check

Run `python3 standards/shared/tools/check_code_structure.py <changed-source-paths>` after code changes.
Use the matching language analyzer and record the result.
A missing parser or manual check is NOT VERIFIED, not PASS.
Refactor oversized functions or components before accepting the change.

## Identifier naming and code formatting

### Platform and toolchain rules

- Preserve runtime wire field names, generated declarations, library interfaces, and mapped type keys.
- Use the configured TypeScript compiler and type-aware lint rules for approved source.

### Project conventions

- Use `camelCase` for functions, variables, parameters, properties, and ordinary constants.
- Use `PascalCase` for classes, type aliases, interfaces, and enum type names.
- Do not prefix interfaces with `I`; TypeScript interfaces are named like other types.
- Use `UPPER_SNAKE_CASE` only for deliberately shared fixed configuration constants.
- Name Boolean fields for their true state and use clear unit suffixes, such as `timeoutMs`.
- Use the approved project-local formatter configuration for indentation, quotes, and semicolons.
- For TypeScript in a JavaScript toolchain, follow the formatter values in `javascript.md`.
- Preserve public discriminant values when they cross a data or protocol boundary.

### Verification

Run `tsc --noEmit`, approved type-aware ESLint rules, and a formatter check on changed TypeScript.

**Reference:** https://typescript-eslint.io/rules/naming-convention/

## File names and file placement

### Platform and toolchain rules

- Keep `tsconfig.json` in the configured TypeScript project root when it is used.
- Use `.ts` for TypeScript modules and `.tsx` for files that contain JSX.
- Use `.d.ts` for declaration files and preserve package type entry paths.
- Configure `rootDir` and `outDir` to keep generated files out of source.
- Preserve source paths referenced by import aliases and package export mappings.
- Apply framework-reserved route filenames before generic naming preferences.

### Project conventions

- Put authored TypeScript code in `src/` unless a selected framework owns the files.
- Group feature code in `src/features/<feature>/`.
- Use lowercase kebab-case for ordinary modules, such as `order-status.ts`.
- Name React components in PascalCase, such as `OrderSummary.tsx`.
- Name tests `order-status.test.ts` or `OrderSummary.test.tsx` beside their owner.
- Keep hand-authored declarations with their package or one approved `types/` owner.
- Keep generated JavaScript and declarations in approved build output.
- Do not duplicate source trees across `src/`, `source/`, and `lib/`.

# TypeScript

**Goal:** the compiler finds type errors before the code runs, and runtime checks protect the data that types cannot.

## Settings

1. Start from [../assets/tsconfig.json](../assets/tsconfig.json). It turns on `strict`, `noUncheckedIndexedAccess`, and `exactOptionalPropertyTypes`.
2. Do not turn off a strict setting to make the build pass. Fix the types.
3. Run `npx tsc --noEmit` before each hand-in.
4. Add `typescript-eslint` to the ESLint config for type-aware rules.
5. Before you upgrade TypeScript to a new major version, check that `typescript-eslint` supports that version.

## Types

1. Use `unknown` for data that is not validated yet. Narrow it before you read a field.
2. Use `any` only at a boundary with untyped code. Add a comment that says why.
3. Do not use `as` to force a type on network data. Validate it.
4. Use a union with a `kind` field for results with different shapes: `{ kind: "found", invoice }` or `{ kind: "not_found" }`.
5. Name types in `PascalCase`. Do not add an `I` prefix to interfaces.
6. Use `.ts` for code and `.tsx` for code that contains JSX.

## Runtime validation

Types disappear when the code runs. A response can have any shape.

1. Validate each response, message, and stored value at the boundary.
2. Write a small type guard for a simple shape.
3. For many shapes, use one schema library. Get approval before you add it.
4. Test the guard with valid, invalid, missing, and extra fields.

```ts
type Invoice = { id: string; totalCents: number };

/** Returns true when the value has the Invoice fields with the right types. */
function isInvoice(value: unknown): value is Invoice {
    if (typeof value !== "object" || value === null) return false;
    const record = value as Record<string, unknown>;
    return typeof record.id === "string" && typeof record.totalCents === "number";
}
```

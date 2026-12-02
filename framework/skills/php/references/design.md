# Types and design

## Types

1. Give every parameter and return value a native type when PHP supports it, unless a framework override says otherwise.
2. Use a nullable type only when `null` has a real meaning.
3. Document array element types and shapes in PHPDoc when PHP cannot express them.
4. Use an enum or validated value type for closed value sets.
5. Do not use a plain `array` as a hidden replacement for a public input contract.
6. Keep IDs for different domains apart. Do not pass an account ID where an invoice ID is expected.
7. When a framework requires an untyped callback parameter, validate it inside the callback before use.
8. Do not use dynamic properties or reflection when normal typed objects will work.

## Parameters and request objects

1. Use ordinary typed parameters for one or two related values.
2. Prefer a named, validated request object for three independent options; use one for more than three.
3. Use a typed request object for public operations with optional or evolving inputs.
4. Do not use a request object to hide unrelated responsibilities.
5. Do not put the trusted actor or permission decisions in an untrusted request object.

```php
final readonly class ApproveInvoiceRequest
{
    public function __construct(
        public string $invoiceId,
        public int $expectedVersion,
        public string $reason,
        public bool $notifyOwner = false,
    ) {}
}
```

## Classes and control flow

1. Give each class one clear responsibility. Keep transport (HTTP, CLI) and domain decisions separate.
2. Put a repeated domain rule in one named service. Do not copy it into controllers or templates.
3. Return early for invalid preconditions when it makes the code clearer.
4. Use explicit branches for permission and transaction decisions.
5. Do not hide writes in constructors, getters, or serialization methods.
6. Prefer immutable value objects for identifiers, money, dates, and versioned requests.
7. Inject dependencies through constructors or method parameters. Avoid global state.
8. Do not create an abstraction only to make a file shorter.

## Function structure

Decide what becomes a function with the `code-design` skill. This section covers only the PHP checker.

1. Run `scripts/check_php_structure.php` on changed files before handing in a change.
2. The checker flags a function for review when it has one of these:
   - More than 60 lines.
   - More than 15 branch points.
   - Control structures nested more than 3 deep.
3. Resolve each flag as `code-design` describes: split the function, or add `structure-reviewed: <reason>` to its DocBlock.
4. Keep transaction and authorization behavior intact when refactoring, and run the tests after.

The checker is a heuristic that finds functions worth a second look. It does not judge design.

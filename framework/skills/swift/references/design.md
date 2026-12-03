# Swift design

## Types

1. Use `struct` for values. Use `class` only when shared identity is needed. Mark classes `final` unless they are designed for inheritance.
2. Use `enum` for a closed set of cases. Use associated values for data that belongs to one case.
3. Use `let` by default. Use `var` only for values that change.
4. Use a typed request value when several arguments form one operation. Do not make a long list of parameters part of a public API.
5. Use protocols for real abstractions and test boundaries. Do not add a protocol for each type.
6. Set access control on purpose. Use `private` and `internal` by default. Make an API `public` only when another module needs it.

## Optionals

1. Use `guard let` to leave early when a value is missing.
2. Use `??` only when the default value is correct, not to hide a failure.
3. Use an implicitly unwrapped optional (`Type!`) only for values set before first use, such as Interface Builder outlets.

## Errors

1. Define error types as enums that conform to `Error`.
2. Use typed throws (`throws(OrderError)`) when the caller handles each case.
3. Catch only errors you can handle. Do not use `try?` to ignore an error that matters.
4. Return `Result` only for APIs that store or pass a result, such as callbacks.
5. Keep side effects and I/O out of pure calculations.

## Performance

1. Measure with Instruments before you optimize.
2. Look for main-actor blocking, memory growth, allocations, and repeated work.
3. Large structs that change inside a loop can copy each time. Check them in hot paths.
4. Use `lazy` collections and `ContiguousArray` only where a measurement shows a need.
5. Do not create the same formatter, decoder, or regular expression in a loop. Create it once.

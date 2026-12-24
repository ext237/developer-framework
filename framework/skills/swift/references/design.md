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
4. Use the form of an API that cannot fail, when it has one. Do not force unwrap the form that can fail.

| Do not write | Write |
| --- | --- |
| `String(data: data, encoding: .utf8)!` | `String(decoding: data, as: UTF8.self)` |
| `text.data(using: .utf8)!` | `Data(text.utf8)` |
| `URL(string: "https://example.com")!` for a fixed address | `URL(string:)` with `guard let`, or a `static let` that a test checks |
| `array.first!` | `guard let first = array.first` |

5. An implicit member, such as `.text(id)`, needs a known type. Give the type in the declaration: `let values: [SQLiteValue] = [.text(id)]`.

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
6. Do not make a retain cycle. A closure that an object stores captures that object with `[weak self]`. Check memory growth with the Xcode memory graph.

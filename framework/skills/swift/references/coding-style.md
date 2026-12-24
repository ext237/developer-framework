# Swift coding style

Follow the [Swift API Design Guidelines](https://www.swift.org/documentation/api-design-guidelines/).
The names here are examples. Use the project's recorded convention when it has one.
Keep names that protocol requirements, overrides, Objective-C selectors, or public callers need.

## Names

| Element | Form | Example |
| --- | --- | --- |
| Type, protocol | `UpperCamelCase` | `OrderRepository` |
| Function, property, variable, parameter, enum case, constant | `lowerCamelCase` | `saveOrder`, `maxRetries` |
| Boolean | `is`, `has`, or `can` + the true state | `isEnabled`, `hasAccess` |
| Protocol for a capability | `-able` or `-ing` | `Cancellable` |

1. Make each call site read as an English phrase: `orders.remove(at: index)`.
2. Omit words that repeat the type: `remove(_ order:)`, not `removeOrder(_ order:)`.
3. Name a function with side effects as a verb: `sort()`. Name a function that returns a new value with `-ed` or `-ing`: `sorted()`.
4. Omit an argument label only when the call reads better without it.
5. Follow the project's configured identifier-length rule and its exceptions. For example, when the minimum is 3 characters, do not invent shorter names.

## Formatting

1. Use 4 spaces, unless the Xcode project records another width.
2. Keep line length, wrapping, and trailing commas in one swift-format file. Start from [../assets/swift-format-template.json](../assets/swift-format-template.json).
    Read the project's SwiftLint configuration before writing Swift. Follow its force-unwrap and naming rules.
3. Run `swift format --in-place --recursive Sources Tests`. Do not format by hand.
    In a sandbox, format files in the writable project checkout.
    If formatting is blocked, continue the source edits and report the formatter as NOT RUN.

## Documentation comments

1. Add `///` comments to public declarations and complex functions.
2. Describe the input rules, the return value, the errors, and the side effects.
3. Describe the authorization and data rules at service boundaries.

## Package layout

```text
Package.swift
Package.resolved
Sources/
    OrderKit/
        Orders/OrderRepository.swift
        Resources/
Tests/
    OrderKitTests/
        Orders/OrderRepositoryTests.swift
```

1. Keep `Package.swift` at the package root.
2. Put target code in `Sources/<TargetName>/` and tests in `Tests/<TargetName>Tests/`. Use a custom path only when `Package.swift` declares it.
3. Name a file for its main type: `OrderRepository.swift`. Name its tests `OrderRepositoryTests.swift`.
4. Group code by feature inside each target. Do not add a folder of loose helpers.
5. Declare resources in `Package.swift`.
6. Keep `.build/` and derived data out of source control.
7. For an app target, follow the `apple-apps` skill.

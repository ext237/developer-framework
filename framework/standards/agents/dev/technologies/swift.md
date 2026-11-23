# Swift Code Standard

**Use when:** Work includes Swift source, Swift packages, Apple applications, or Swift command-line programs.

## Language and API design

1. Set the approved Swift version and minimum supported platform versions.
2. Use descriptive `UpperCamelCase` type names and `lowerCamelCase` members.
3. Name Boolean values for the condition that makes them true.
4. Use `struct` for value semantics when identity is not required.
5. Use `class` when shared identity or reference behavior is necessary.
6. Use `enum` for a closed set of named cases.
7. Make access control explicit. Expose only required public interfaces.
8. Use typed request values when several independent arguments form one operation.
9. Do not expose a large positional parameter list as a public contract.
10. Prefer immutable values. Keep shared mutable state inside an approved owner.

## Functions and documentation

1. Give each named function one observable responsibility.
2. Use names that describe the result or effect of an operation.
3. Add Swift documentation comments to public and nontrivial named functions.
4. Describe important input rules, return values, errors, and side effects.
5. Document authorization and data-exposure rules at service boundaries.
6. Use `throws` for failures that the caller must handle.
7. Do not use `try!` or force unwraps on values controlled by external input.
8. Return a typed result instead of hiding a failure in an empty value.
9. Keep side effects and external I/O outside pure data calculations.

## Concurrency and state

1. Use structured concurrency for new asynchronous operations where supported.
2. Isolate shared mutable state with an actor or another approved mechanism.
3. Use `@MainActor` for state that must be changed on the main UI actor.
4. Do not block the main actor with file, network, or database work.
5. Pass cancellation through asynchronous work when cancellation is supported.
6. Make retries safe for operations that can write or create records.
7. Treat `Sendable` and isolation warnings as issues to resolve, not suppress.
8. Define ownership and cleanup for tasks that can outlive a view or request.

## Security and dependencies

1. Treat network data, file content, URLs, and command arguments as untrusted.
2. Validate data before use. Check authorization before protected reads and writes.
3. Apply field-level authorization to data returned from remote services.
4. Store secrets through an approved secure storage service, such as Keychain.
5. Do not put credentials in source, user defaults, logs, or diagnostic traces.
6. Use approved TLS and server trust validation for remote connections.
7. Review each Swift package and its dependencies before installation.
8. Obtain human project manager approval before adding a package.
9. Do not introduce arbitrary executable plug-ins without an approved trust model.

## Tests and performance

1. Run the approved Swift compiler checks and tests for changed targets.
2. Use Swift Testing or XCTest according to the approved project test plan.
3. Test success, invalid input, denied access, failures, cancellation, and retries.
4. Measure main-actor blocking, memory growth, allocations, and repeated work.
5. Check large value copies and repeated object creation in hot paths.
6. Use Instruments or approved profiling tools when measurements are required.
7. Record the tested toolchain, platform, commit, and actual test results.
8. Run the shared performance impact assessment on every code change.
9. Run `standards/shared/tools/check_code_structure.py` and record Swift as NOT VERIFIED until a reviewed Swift analyzer executes.
10. Require an independent review of function length, branching, and cohesion.

## Official reference

[Swift documentation](https://docs.swift.org/swift-book/documentation/the-swift-programming-language/)

## Identifier naming and code formatting

### Platform and toolchain rules

- Follow the Swift API Design Guidelines for declarations and external argument labels.
- Use `UpperCamelCase` for types and protocols. Use `lowerCamelCase` for other declarations.
- Preserve protocol requirements, overrides, Objective-C selectors, and published API names.

### Project conventions

- Name methods so their meaning is clear at each call site. Omit redundant type words.
- Use `lowerCamelCase` for functions, parameters, properties, local variables, and enum cases.
- Use `is`, `has`, or `can` for Boolean conditions when the name reads naturally.
- Name constants in `lowerCamelCase`, not all capitals.
- Prefer meaningful parameter labels; omit a label only when the API reads better without it.
- Use four-space indentation in this template unless an approved Xcode project selects another style.
- Keep line wrapping and trailing-comma decisions in one approved swift-format configuration.

### Verification

Run the approved `swift-format lint --strict` check and Swift compiler tests for affected targets.

**Reference:** https://www.swift.org/documentation/api-design-guidelines/

## File names and file placement

### Platform and toolchain rules

- A Swift package uses a `Package.swift` manifest at the package root.
- Swift Package Manager looks for target code in `Sources/<TargetName>/` by default.
- Swift Package Manager looks for tests in `Tests/<TargetName>Tests/` by default.
- If a target declares a custom path, use that declared path instead of the default.
- Preserve target names and declared resource paths in `Package.swift`.

### Project conventions

- Use PascalCase type filenames, such as `OrderRepository.swift`.
- Name a matching test file `OrderRepositoryTests.swift`.
- Group code by feature inside each target rather than by generic helper folders.
- Put package resources in `Sources/<TargetName>/Resources/` when configured there.
- Declare resource processing or copying in the package manifest.
- Keep `.build/` and other generated output out of tracked source.
- For an app target, follow the iOS or macOS guide instead of this package layout.
- Use OS logging or approved app state paths, not repository log files.

## Swift generated paths

Ignore locally generated Swift Package Manager `.build/` output.
Keep `Package.swift` and required resolved dependency records in their native paths.
Keep generated Apple build products and derived data outside tracked package source.

## Technology terms

| Term | Type | Meaning |
| --- | --- | --- |
| Swift | Noun | A programming language used for Apple apps and other programs. |

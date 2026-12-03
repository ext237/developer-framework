# Swift review checks

Run these with the checks in [security.md](security.md).

- Functions follow the `code-design` skill. Security-sensitive logic is in its own named function.
- SwiftLint reports no function length or cyclomatic complexity items. Each disabled rule has a reason.
- No `if`, loop, or `switch` blocks are nested deeper than 3. SwiftLint does not check this. Read the code.
- The build has no concurrency warnings. Each `@unchecked Sendable` and `nonisolated(unsafe)` has a reason.
- Each unstructured `Task` has an owner that cancels it.
- The main actor does not do file, network, or database work.
- Values are structs or enums unless identity is needed.
- No force unwraps on external values. Errors are not hidden with `try?`.
- Public declarations have documentation comments that match the behavior.
- No new package, plug-in, or macro without approval.
- swift-format, SwiftLint, the build, and the tests ran. The commands and results are recorded.

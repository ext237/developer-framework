# Swift testing

1. Use Swift Testing (`import Testing`, `@Test`, `#expect`) for new tests. Keep XCTest for UI tests and for existing tests.
2. Name a test for the behavior: `@Test("Saving another user's order is denied")`.
3. Use parameterized tests (`@Test(arguments:)`) for input tables.
4. Test success, invalid input, denied access, failures, cancellation, and retries.
5. Test actor code with concurrent calls.
6. Use fakes for the network, the clock, and the file system.
7. Run the checks:

```sh
swift format lint --strict --recursive Sources Tests
swiftlint lint --no-cache --strict
swift build
swift test
```

8. For an app, run `xcodebuild test` with the scheme and the destination. Limit it with `-only-testing:<Target>/<Suite>/<test>`. For packages, use `swift test --filter <name>`.
9. Compile new acceptance tests before Ready. When a signature is missing, use an editable scaffold that returns an unfinished result or throws an error. The test must fail without crashing the runner.
10. Use `@Test(arguments:)` for rules over generated inputs or a fully enumerated bounded domain. Include boundary values. Assert the same rule for each input.
11. Record the Xcode or toolchain version, the platform, the commit, the commands, and the results.
12. Use descriptive names in tests. Use `profileName` or `zeroValue` in place of single-letter names.
13. Never use `try!`, `as!`, or force unwraps in tests. Use `try #require(value)` in Swift Testing and `try XCTUnwrap(value)` in XCTest.
14. Before Ready, run `swiftlint lint --no-cache --strict <test-file>` on each new or changed Swift acceptance test. Run it from the directory with the project's SwiftLint config. Fix each failure before handoff.
15. Run SwiftLint with `--no-cache` in Codex so the lint run does not need to write to a user cache.
16. If a Swift command is blocked, continue the source edits and the checks that can run. Record the blocked check as NOT RUN and give the exact error. Run the check before Ready or handoff when the workflow requires it.

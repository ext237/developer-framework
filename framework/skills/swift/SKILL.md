---
name: swift
description: Swift language standards for secure code, value types, optionals, errors, Swift 6 concurrency and data-race safety, API naming, formatting, Swift packages, and testing. Use when writing, changing, reviewing, or testing Swift code - app code, Swift packages, server code, or command-line tools.
license: MIT
metadata:
  author: "Joe Lippeatt"
  copyright: "Copyright (c) 2026 Joe Lippeatt"
  source: "https://github.com/ext237/developer-framework"
  notice: "Keep the license and copyright notice in each copy of this skill."
---

# Swift

These rules apply to all Swift code. The `swiftui` skill adds the rules for SwiftUI views. The `apple-apps` skill adds the rules for iOS and macOS apps: signing, privacy, and distribution.

## Always apply

1. Record the Swift version, the language mode, and the minimum platform versions. Use the Swift 6 language mode for new code.
2. Treat network data, files, URLs, arguments, and pasteboard content as untrusted. Validate them with `Codable` types and explicit checks.
3. Check authorization in the service that owns the data. A hidden control is not an access check.
4. Never use `try!`, `as!`, or a force unwrap (`!`) on a value that external input controls.
   Follow the project's SwiftLint rules for all other values. The framework's default SwiftLint configuration rejects force unwraps, force casts, and force try.
5. Use `throws`, or typed `throws(ErrorType)`, for failures the caller must handle. Do not hide a failure in an empty value.
6. Isolate shared mutable state with an actor or `@MainActor`. Fix each `Sendable` and isolation error. Do not suppress them with `@unchecked Sendable` or `nonisolated(unsafe)` without a written reason.
7. Use structured concurrency: `async let` and task groups. Each unstructured `Task` has an owner that cancels it.
8. Do not block the main actor with file, network, or database work.
9. Store secrets in the Keychain. Never in source, `UserDefaults`, logs, or plist files.
10. Shape functions by what they do: follow the `code-design` skill. Put each security-sensitive decision in its own named function.
11. Follow the project's swift-format and SwiftLint configuration. Run tests only on request and at the milestone end. Record a check that did not run as NOT RUN.
12. Do not add a Swift package or a build plug-in without human approval.

## Read more only when needed

| When the task involves | Read |
| --- | --- |
| Input, authorization, secrets, TLS, files, processes, packages | [references/security.md](references/security.md) |
| Value and reference types, optionals, errors, access control, performance | [references/design.md](references/design.md) |
| Actors, `Sendable`, tasks, cancellation, the main actor | [references/concurrency.md](references/concurrency.md) |
| Naming, formatting, documentation comments, package layout | [references/coding-style.md](references/coding-style.md) |
| Writing or running tests | [references/testing.md](references/testing.md) |
| Reviewing a Swift change | [references/review.md](references/review.md) and [references/security.md](references/security.md) |

## Tools and files

- [tools.json](tools.json): swift-format, SwiftLint, and Swift Testing.
- [assets/swiftlint-template.yml](assets/swiftlint-template.yml): SwiftLint rules, with the structure limits from the `code-design` skill. Copy it to `.swiftlint.yml` at the project root, and change the paths to the project's targets. SwiftLint does not check `if`, loop, or `switch` nesting. Read the code for nesting deeper than 3.
- [assets/swift-format-template.json](assets/swift-format-template.json): swift-format settings. Copy it to `.swift-format`.

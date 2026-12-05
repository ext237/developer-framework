---
name: csharp
description: C# and .NET standards for secure code, nullable types, analyzers, async code, dependency injection, errors, resources, performance, formatting, project layout, NuGet packages, and testing. Use when writing, changing, reviewing, or testing C# code - ASP.NET Core services, libraries, console tools, workers, or desktop apps.
license: MIT
metadata:
  author: "Joe Lippeatt"
  copyright: "Copyright (c) 2026 Joe Lippeatt"
  source: "https://github.com/ext237/developer-framework"
  notice: "Keep the license and copyright notice in each copy of this skill."
---

# C# and .NET

These rules apply to all C# code. The `windows-apps` skill adds the rules for WinUI and WPF desktop apps. The `http-api` skill adds the rules for web APIs.

## Always apply

1. Record the .NET SDK in `global.json` and the target framework in the project files. Use a supported release, such as .NET 10 LTS.
2. Turn on nullable reference types, the built-in analyzers, and warnings as errors in `Directory.Build.props`.
3. Treat each external value as untrusted: arguments, files, configuration, request data, and responses from other services.
4. Validate input at the boundary. Derive the acting user from the verified identity. Authorize each protected operation, record, and field.
5. Use parameters for SQL, through EF Core or the data library. Never build SQL from strings with input.
6. Never use `BinaryFormatter`, or turn on polymorphic type names for untrusted JSON.
7. Use `async` and `await` from end to end. Pass `CancellationToken`. Never block on a task with `.Result` or `.Wait()`.
8. Dispose each owned resource with `using` or `await using`.
9. Throw specific exceptions for failures a caller can handle. Never catch an exception to return a false success.
10. Shape methods by what they do: follow the `code-design` skill. Put each security-sensitive decision in its own named method.
11. Run `dotnet format --verify-no-changes`, `dotnet build`, and `dotnet test` before handing in a change.
12. Do not add a NuGet package without human approval.

## Read more only when needed

| When the task involves | Read |
| --- | --- |
| Input, authorization, SQL, serialization, secrets, logging, local HTTP services | [references/security.md](references/security.md) |
| Types, records, nullability, errors, async code, dependency injection, performance | [references/design.md](references/design.md) |
| Naming, formatting, XML comments, solution and project layout | [references/coding-style.md](references/coding-style.md) |
| Writing or running tests | [references/testing.md](references/testing.md) |
| Reviewing a C# change | [references/review.md](references/review.md) and [references/security.md](references/security.md) |

## Tools and files

- [tools.json](tools.json): the .NET SDK, `dotnet format`, the analyzers, xUnit, and the NuGet audit.
- [assets/Directory.Build.props](assets/Directory.Build.props): nullable types, analyzers, warnings as errors, and the NuGet audit for each project in the solution.
- [assets/editorconfig-template.ini](assets/editorconfig-template.ini): C# naming and formatting rules. Copy it to `.editorconfig` at the repository root.

# C# and .NET Code Standard

**Use when:** Work includes C# services, .NET applications, libraries, or command-line programs.

## Project and language rules

1. Record the approved .NET SDK, target framework, and supported runtime versions.
2. Use nullable reference types and the approved analyzer severity rules.
3. Use descriptive `PascalCase` types, methods, and public members.
4. Use descriptive `camelCase` parameters and local variables.
5. Use one approved naming rule for private fields across the project.
6. Use interfaces only where a real abstraction or test boundary needs them.
7. Keep dependency injection scoped to approved services and lifetimes.
8. Prefer immutable data transfer types for stable inputs and results.
9. Use a typed request object for three independent options or complex public inputs.
10. Do not use untyped dictionaries as replacements for validated service contracts.

## Functions and documentation

1. Give each method one clear and testable responsibility.
2. Document nontrivial classes and public methods with XML documentation comments.
3. Explain important errors, returned data, permissions, and side effects.
4. Use explicit exception types for failures callers can handle.
5. Do not catch an exception to return a false success result.
6. Use `IDisposable` or `IAsyncDisposable` for owned disposable resources.
7. Preserve cancellation for async operations that support it.
8. Avoid synchronous waits on asynchronous UI or server operations.
9. Keep CPU-heavy work off the UI thread.

## Security and data

1. Validate external input before using it in a trusted service.
2. Authenticate and authorize each protected operation, record, and field.
3. Filter protected output before serializing it for a caller or view.
4. Use parameterized database access and approved transaction boundaries.
5. Do not use dynamic code compilation with untrusted input.
6. Protect local secrets using approved OS or service facilities.
7. Use structured logging without credentials or protected record values.
8. Review new NuGet packages and their transitive dependencies before use.
9. Obtain human project manager approval for every new package or library.
10. Validate expected HTTP Host values on internal .NET HTTP services.
11. Bind local development listeners explicitly to `127.0.0.1`.

## Tests and performance

1. Run `dotnet build` with the approved configuration and analyzer settings.
2. Run `dotnet test` for the affected projects and integration boundaries.
3. Run `dotnet format --verify-no-changes` when configured for the project.
4. Test allowed and denied actions, invalid inputs, cancellation, and concurrency.
5. Test disposal, retries, and rollback for affected durable operations.
6. Check allocations, LINQ materialization, and repeated enumeration in hot paths.
7. Measure memory, CPU, latency, and thread pool pressure as applicable.
8. Record SDK version, environment, exact commit, and observed results.
9. Run the shared performance impact assessment on every source change.
10. Run `standards/shared/tools/check_code_structure.py` and record C# as NOT VERIFIED without an approved analyzer.
11. Require a separate review of method complexity and file responsibilities.

## Official reference

[.NET documentation](https://learn.microsoft.com/en-us/dotnet/)

## Identifier naming and code formatting

### Platform and toolchain rules

- Use valid C# identifiers and preserve names required by overrides, interfaces, and serialization contracts.
- Keep accessible public names compatible with existing callers and the approved .NET API surface.

### Project conventions

- Use `PascalCase` for namespaces, types, methods, properties, events, and public constants.
- Use `camelCase` for local variables and parameters.
- Use `_camelCase` for private instance fields and `s_camelCase` for private static fields.
- Prefix interface names with `I`, followed by a descriptive PascalCase name.
- Use `Async` for methods returning asynchronous work, except established framework overrides.
- Name Boolean properties and variables by their true state, such as `IsEnabled` or `hasAccess`.
- Use four spaces and Allman braces. Commit C#-specific EditorConfig rules for symbols and formatting.

### Verification

Run `dotnet format --verify-no-changes`, build analyzers, and project tests with approved configuration.

**Reference:** https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/coding-style/identifier-names

## File names and file placement

### Platform and toolchain rules

- Keep each `.csproj` with its owning .NET project files.
- Preserve names referenced by project files, MSBuild imports, namespaces, and resource metadata.
- Use the exact `Directory.Build.props` or `Directory.Build.targets` names if those files exist.
- Preserve native `.sln` or `.slnx` names when the solution uses them.
- Follow the selected .NET application template and SDK output rules.
- For a file-based .NET app, use its native entry-point form rather than inventing a `.csproj`.

### Project conventions

- Keep the solution file at the repository root when the project has one.
- Place applications and libraries in `src/<Product>.<Role>/`.
- Place tests in `tests/<Product>.<Role>.Tests/`.
- Use PascalCase for type filenames, such as `OrderService.cs`.
- Make namespace components match the approved project and folder names.
- Keep the `Program.cs` entry point in its owning project when it exists.
- Place web controllers and endpoint handlers in the server project.
- Keep `appsettings.json` with the project that reads it. Never commit secrets.
- Keep generated `bin/`, `obj/`, and test results out of tracked source.
- Use structured logs or the approved platform log destination.
- Do not duplicate one project across `src/`, `source/`, and `lib/`.

## .NET generated paths

Ignore generated project `bin/` and `obj/` directories in .NET projects.
Preserve project, solution, and approved package dependency files.
Keep test results and local build caches out of tracked source.

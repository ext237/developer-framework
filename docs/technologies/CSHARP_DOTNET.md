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
10. Run `tools/check_code_structure.py` and record C# as NOT VERIFIED without an approved analyzer.
11. Require a separate review of method complexity and file responsibilities.

## Official reference

[.NET documentation](https://learn.microsoft.com/en-us/dotnet/)

## File placement, directory layout, and naming

- Keep the `.sln` or `.slnx` solution file at the repository root.
- Put each application or library project under `src/<Product>.<Role>/`.
- Put matching test projects under `tests/<Product>.<Role>.Tests/`.
- Keep each `.csproj` inside its owning project directory.
- Use PascalCase for namespaces, type names, folders that mirror namespaces, and `.cs` filenames.
- Keep the main program entry in the native `Program.cs` file when applicable.
- Place feature-owned services, models, and adapters inside the owning project.
- Keep ASP.NET controllers and endpoints in their selected server project.
- Store non-secret settings in the native `appsettings.json` owner when applicable.
- Keep `bin/`, `obj/`, test results, and generated files out of version control.
- Use structured console or approved provider logs, not tracked root log files.
- Do not create competing `source/`, `src/`, and `lib/` trees for the same projects.
- Follow [`FILE_ORGANIZATION.md`](../standards/FILE_ORGANIZATION.md) for shared rules.

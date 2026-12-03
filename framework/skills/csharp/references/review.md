# C# review checks

Run these with the checks in [security.md](security.md).

- Methods follow the `code-design` skill. Security-sensitive logic is in its own named method. No C# structure checker exists here, so check method length, branches, and nesting by reading the code.
- The build has no new warnings. No new `#pragma warning disable` or `!` without a reason.
- Data transfer types are records or typed classes, not dictionaries.
- Async code passes `CancellationToken` and does not block on tasks.
- Owned resources are disposed. `HttpClient` comes from the factory.
- Service lifetimes are correct. No scoped service is in a singleton.
- No query runs inside a loop. No `IEnumerable` is enumerated twice.
- Expected failures throw specific exceptions. No catch hides an error.
- Public members have XML documentation comments that match the behavior.
- No new package without approval.
- `dotnet format`, `dotnet build`, and `dotnet test` ran. The commands and results are recorded.

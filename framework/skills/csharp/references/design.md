# C# design

## Types

1. Use `record` or `record struct` for immutable data transfer types.
2. Use `required` and `init` properties for values a caller must set.
3. Use a typed options object for a method with more than 3 independent options.
4. Do not use `Dictionary<string, object>` in place of a typed contract.
5. Add an interface only for a real second implementation or a test boundary.
6. Mark classes `sealed` unless they are designed for inheritance.
7. Fix nullable warnings. Use `!` only with a comment that says why the value cannot be null.

## Errors

1. Throw specific exceptions: `ArgumentException`, `InvalidOperationException`, or a project exception type.
2. Use `ArgumentNullException.ThrowIfNull` and the other `ThrowIf` helpers for argument checks.
3. Catch only exceptions you can handle. Log and rethrow with `throw;`, not `throw ex;`.
4. Return a result type for expected business failures when the project uses one. Use it the same way everywhere.
5. In ASP.NET Core, map exceptions to problem details with the exception handler. See the `http-api` skill.

## Async code

1. Make a method `async` from the entry point to the I/O call.
2. Pass `CancellationToken` to each async method that supports it.
3. Never use `.Result`, `.Wait()`, or `GetAwaiter().GetResult()` on a task in application code.
4. Do not use `async void`, except for event handlers.
5. Use `ConfigureAwait(false)` in library code.
6. Keep CPU-heavy work off the UI thread and the request thread. Use `Task.Run` in a desktop app, and a background service or queue in a web app.
7. Use `Channel<T>` or `SemaphoreSlim` to limit concurrent work.

## Resources

1. Dispose owned `IDisposable` and `IAsyncDisposable` objects with `using` or `await using`.
2. Use `IHttpClientFactory` for `HttpClient`. Do not create a new `HttpClient` for each request.
3. Set a timeout on each outgoing call. Use the resilience handler for retries.

## Dependency injection

1. Register each service with the shortest correct lifetime: transient, scoped, or singleton.
2. Never inject a scoped service, such as a `DbContext`, into a singleton.
3. Use constructor injection. Do not use the service locator pattern.
4. Bind configuration to typed options classes with validation on start.

## Performance

1. Do not enumerate an `IEnumerable` more than once. Materialize it with `ToList()` when you need it twice.
2. Do not run a query inside a loop. Load the related data in one query.
3. Use `AsNoTracking()` for read-only EF Core queries.
4. Measure before you optimize. Use BenchmarkDotNet for hot paths, and `dotnet-counters` or `dotnet-trace` for memory, CPU, and thread pool pressure.
5. Use `Span<T>`, pooling, and `StringBuilder` only where a measurement shows a need.

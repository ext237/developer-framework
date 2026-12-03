# C# testing

1. Use the project's test framework. Use xUnit for new projects.
2. Name a test for the behavior: `SaveOrder_WithOtherUsersOrder_ReturnsForbidden`.
3. Test allowed and denied actions, invalid input, cancellation, and concurrent calls.
4. Test disposal, retries, and rollback for durable operations.
5. Use `WebApplicationFactory` for ASP.NET Core integration tests.
6. Use a real database engine in a container for data tests when the project allows it. The EF Core in-memory provider does not behave like a real database.
7. Use fakes for time (`TimeProvider`) and outgoing HTTP calls.
8. Run the tests:

```sh
dotnet format --verify-no-changes
dotnet build --configuration Release
dotnet test --configuration Release
```

9. Record the SDK version, the environment, the commit, the commands, and the results.

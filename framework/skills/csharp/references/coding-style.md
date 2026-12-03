# C# coding style

The names here are examples. Use the project's recorded convention when it has one.
Keep names that overrides, interfaces, serialization contracts, or public callers need.

## Names

| Element | Form | Example |
| --- | --- | --- |
| Namespace, type, method, property, event, constant | `PascalCase` | `OrderService`, `MaxRetries` |
| Interface | `I` + `PascalCase` | `IOrderStore` |
| Parameter, local variable | `camelCase` | `orderId` |
| Private instance field | `_camelCase` | `_orderStore` |
| Private static field | `s_camelCase` | `s_defaultOptions` |
| Async method | Name + `Async` | `SaveOrderAsync` |
| Boolean | The true state | `IsEnabled`, `hasAccess` |

## Formatting

1. Use 4 spaces and Allman braces: each brace on its own line.
2. Use file-scoped namespaces.
3. Use `var` when the type is clear from the right side.
4. Keep the rules in `.editorconfig`. Start from [../assets/editorconfig-template.ini](../assets/editorconfig-template.ini).
5. Run `dotnet format`. Do not format by hand.

## Comments

1. Add XML documentation comments (`///`) to public types and members.
2. Describe the errors, the returned data, the permissions, and the side effects.
3. Turn on `GenerateDocumentationFile` for libraries.

## Solution layout

```text
Product.slnx
global.json
Directory.Build.props
Directory.Packages.props
.editorconfig
src/
    Product.Api/
        Program.cs
        appsettings.json
    Product.Core/
        Orders/OrderService.cs
tests/
    Product.Core.Tests/
        Orders/OrderServiceTests.cs
```

1. Keep the solution file at the repository root. Use `.slnx` when the SDK supports it.
2. Put applications and libraries in `src/<Product>.<Role>/`, and tests in `tests/<Product>.<Role>.Tests/`.
3. Name a file for its type: `OrderService.cs`. Put one top-level type in each file.
4. Make namespaces match the project and folder names.
5. Keep `appsettings.json` with the project that reads it. Never commit secrets.
6. Keep `bin/`, `obj/`, and test results out of source control.
7. Use the exact names `Directory.Build.props`, `Directory.Build.targets`, and `Directory.Packages.props`. MSBuild finds them by name.
8. For a single-file app (`dotnet run app.cs`), keep the single-file form. Do not add a project file only for style.

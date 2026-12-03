# C# security

## Input and authorization

1. Bind request data to typed models. Validate them with data annotations, FluentValidation, or explicit checks.
2. Reject unknown fields when the contract does not allow them. Limit request body size and collection lengths.
3. Derive the acting user from `HttpContext.User` or the verified service identity. Never from a request field.
4. Use ASP.NET Core authorization policies for each endpoint. Check record ownership in the handler or service, with resource-based authorization.
5. Map to response models that contain only the fields the caller has permission to see. Do not return EF Core entities.
6. Protect against over-posting: never bind a request directly to an entity.

## Dangerous APIs

| Do not use | With | Use instead |
| --- | --- | --- |
| `BinaryFormatter`, `NetDataContractSerializer`, `SoapFormatter` | Any data | `System.Text.Json` with typed models |
| `TypeNameHandling` other than `None` in Newtonsoft.Json | Untrusted JSON | Typed models, or `System.Text.Json` polymorphism with known types |
| `FromSqlRaw`, `ExecuteSqlRaw`, string-built `SqlCommand` | Any input | `FromSql` with an interpolated string, or `SqlParameter` |
| `Process.Start` with a shell, or a single argument string | Any input | `ProcessStartInfo` with `ArgumentList` and `UseShellExecute = false` |
| `XmlDocument` or `XmlReader` with DTD processing | XML from outside | `DtdProcessing = Prohibit`, which is the default in modern .NET |
| `Path.Combine` with a user value | File names from outside | `Path.GetFullPath`, then check the result is in the allowed folder |
| `System.Random` | Tokens, passwords, keys | `RandomNumberGenerator` |
| `CSharpScript`, `Assembly.Load` of a user file | Any input | A lookup table or a parser |

## Secrets and data

1. Keep secrets out of source and `appsettings.json`. Use user secrets in development, and a vault or environment configuration in production.
2. Protect local secrets with ASP.NET Core Data Protection or the OS store: DPAPI on Windows, the Keychain on macOS.
3. Use structured logging with message templates. Never log credentials, tokens, or protected values.
4. Hash passwords with ASP.NET Core Identity's `PasswordHasher`, or a reviewed Argon2 or PBKDF2 library.

## Web services

1. Set `AllowedHosts` to the expected host names. Do not use `*` in production.
2. Bind a local development service to `127.0.0.1`, not `0.0.0.0` or `*`.
3. Use HTTPS and HSTS outside local development.
4. Use antiforgery tokens for cookie-authenticated forms and requests that change data.
5. Configure CORS with exact origins.
6. Use forwarded headers only from known proxies, with `KnownProxies` or `KnownNetworks`.

## Packages

1. Keep NuGet audit on. Treat a reported vulnerability as a build failure.
2. Review a new package, its maintainer, its license, and its transitive packages before you ask for approval.
3. Use central package management (`Directory.Packages.props`) in solutions with many projects.

## Security review checks

- Input is bound to typed models and validated. No entity is bound directly from a request.
- Each endpoint has an authorization policy. Record access is checked for ownership.
- Responses use response models without protected fields.
- No dangerous API from the table above with input.
- SQL uses parameters.
- Secrets are not in source or logs.
- `AllowedHosts`, CORS, antiforgery, and forwarded headers are set correctly.
- Local services bind to `127.0.0.1`.
- NuGet audit reports no known vulnerability. New packages are approved.

# Swift security

## Input and authorization

1. Decode external data into `Codable` types. Then check ranges, lengths, and formats.
2. Limit the size of downloads, files, and decoded collections.
3. Check authorization before each protected read and write, in the service that owns the data.
4. Filter protected fields from remote data before you show or store them.
5. Validate each URL you open from a link, a deep link, or a user. Allow only expected schemes and hosts.
6. Treat custom URL schemes and universal links as untrusted input. Do not run an action from a link without confirmation.

## Dangerous APIs

| Do not use | With | Use instead |
| --- | --- | --- |
| `try!`, `as!`, force unwrap | Values from outside | `guard let`, `if let`, `try`, `as?` |
| `NSKeyedUnarchiver.unarchiveObject` | Any data | `unarchivedObject(ofClass:from:)` with secure coding |
| `Process` with `/bin/sh -c` | Any input | `Process` with `executableURL` and an `arguments` array |
| `String(format:)` with a user format | Any input | String interpolation |
| `FileManager` paths built from a user name | Any input | `standardizedFileURL`, then check the result is in the allowed folder |
| `Int.random`, `SystemRandomNumberGenerator` for secrets | Tokens, keys | `SecRandomCopyBytes` or CryptoKit |
| `UnsafePointer` and `unsafeBitCast` | Any code | Safe Swift types. Get a review for each unsafe use. |

## Secrets and data

1. Store credentials, tokens, and keys in the Keychain, with the strictest accessibility class that works, such as `kSecAttrAccessibleWhenUnlockedThisDeviceOnly`.
2. Use CryptoKit for hashing, signing, and encryption. Do not write your own cryptography.
3. Never log secrets or personal data. Use `Logger` with `privacy: .private` for dynamic values.
4. Use the data protection classes for files that contain personal data.

## Network

1. Use HTTPS with the default server trust validation.
2. Do not turn off certificate validation, also not in debug builds.
3. Add certificate pinning only with a documented rotation plan.
4. Set a timeout on each request. See the `http-api` skill for retries.

## Packages and plug-ins

1. Review each Swift package, its maintainer, its license, and its dependencies before you ask for approval.
2. Commit `Package.resolved` for apps and tools.
3. Do not add a build tool plug-in or a macro package without approval. These run code on the build machine.

## Security review checks

- External data is decoded into typed values and validated.
- No force unwrap, `try!`, or `as!` on external values.
- Authorization is in the service, not only in the view.
- URLs and deep links are validated before use.
- No dangerous API from the table above with input.
- Secrets are in the Keychain and not in logs.
- TLS validation is on.
- New packages, plug-ins, and macros are approved. `Package.resolved` is committed.

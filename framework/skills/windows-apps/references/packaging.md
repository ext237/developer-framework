# Packaging, signing, and updates

## Choosing a package

| Method | Use for |
| --- | --- |
| MSIX | Most new apps. It gives clean install and uninstall, updates, and a package identity. |
| Microsoft Store | Apps for the public. The Store signs and updates the app. |
| MSI or another installer | Apps that need a driver, a service with special setup, or an enterprise deployment tool that needs MSI |
| Unpackaged, copy the folder | Internal tools only, with approval |

Record the method and the reason before you start the work.

## Signing

1. Sign each executable, DLL, MSIX package, and installer with Authenticode.
2. Keep the signing key in a hardware module or a cloud signing service. Do not keep a key file on a build machine.
3. Add a timestamp to each signature: `signtool sign /fd SHA256 /tr <timestamp-url> /td SHA256`.
4. Check each signed file: `signtool verify /pa /v <file>`.
5. Keep development certificates and passwords out of logs, artifacts, and the repository.
6. Do not trust a development certificate on a user's computer.

## Updates

1. Use MSIX updates with an App Installer file, or the Store, for packaged apps.
2. For other methods, check the signature of each update before you install it.
3. Test install, update, uninstall, rollback after a failed update, and recovery.
4. Keep user data during an update and remove app data on uninstall, by the product rule.

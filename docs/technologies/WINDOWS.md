# Windows Desktop Application Standard

**Use when:** Work changes Windows desktop applications or local helper processes.

Read `CSHARP_DOTNET.md` for C#. Read `POWERSHELL.md` or `CLI.md` for installed tools.

## Platform and UI

1. Record the supported Windows versions and CPU architectures.
2. Select WinUI, WPF, Windows Forms, or native Win32 from approved requirements.
3. Do not replace an approved UI stack solely because a newer one exists.
4. Keep UI controls separate from business and authorization services.
5. Use native accessibility metadata and keyboard navigation.
6. Support screen readers, high contrast, scaling, and larger text.
7. Test keyboard-only operation, focus order, error announcements, and dialogs.
8. Use responsive or resizable layouts that do not clip important controls.
9. Keep slow file, network, and database operations off the UI thread.
10. Show explicit loading, denied, error, and retry states.

## Trust boundaries and system access

1. Treat local files, registry values, arguments, and IPC messages as untrusted.
2. Authenticate local helper and service clients before protected operations.
3. Authorize the actor, requested operation, record, and applicable fields.
4. Never rely on the Windows login alone to establish a server permission.
5. Do not request elevation unless a reviewed feature requires it.
6. Limit registry, filesystem, process, and firewall changes to approved scope.
7. Validate DLL loading paths and executable launch arguments.
8. Protect local data and credentials with approved Windows security facilities.
9. Bind local HTTP management interfaces explicitly to `127.0.0.1`.
10. Reject unexpected HTTP Host values and unapproved cross-origin requests.
11. Test attempts to run administrative actions without proper privileges.

## Packaging, updates, and dependencies

1. Define the approved distribution path before implementation.
2. Choose MSIX or another packaging method based on distribution requirements.
3. Digitally sign release artifacts using protected approved keys.
4. Verify install, update, uninstall, rollback, and recovery behavior.
5. Review every added DLL, NuGet package, runtime, and installer component.
6. Obtain human project manager approval before adding any dependency.
7. Do not disable Windows protections to make an installer succeed.
8. Keep development signing secrets out of shared logs and artifacts.

## Tests and performance

1. Run native unit and integration tests for the chosen UI stack.
2. Run UI automation and manual assistive technology checks.
3. Test supported Windows versions, display scales, and input methods.
4. Verify denied access, file permission failures, and interrupted operations.
5. Test installer trust and final package signature where applicable.
6. Measure startup, memory, idle CPU, UI responsiveness, and I/O.
7. Compare measured results with approved performance targets.
8. Record hardware, OS version, build tools, commit, and actual results.
9. Run the shared performance impact assessment on every source change.
10. Record unsupported native code analyzers as NOT VERIFIED.

## Official reference

[Windows application best practices](https://learn.microsoft.com/en-us/windows/apps/get-started/best-practices)

## File placement, directory layout, and naming

- Put the desktop application in one project, such as `src/<Product>.Desktop/`.
- Keep `App.xaml` and its code-behind in the native WinUI project location.
- Keep each `*.xaml` view with its matching `*.xaml.cs` code-behind file.
- Use project `Views/`, `ViewModels/`, and `Services/` only when those roles exist.
- Put native images and app icons under the generated `Assets/` owner.
- Keep resource dictionaries in `Themes/` when required by the selected UI stack.
- Put Windows packaging manifests with the owning desktop project.
- Put corresponding test projects under `tests/` with matching project names.
- Use PascalCase for C# and XAML filenames and preserve Windows project conventions.
- Store persistent user data in the appropriate application-data location.
- Store logs in a managed system facility or private application-data location.
- Do not put runtime logs or writable data inside the installed program folder.
- Do not create a second `images/` folder when the app already uses `Assets/`.
- Follow [`FILE_ORGANIZATION.md`](../standards/FILE_ORGANIZATION.md) for shared rules.

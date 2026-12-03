# Windows app testing

## Tests

1. Test view models and services with the `csharp` skill's unit tests.
2. Run UI automation tests with UI Automation (FlaUI, or Appium with the Windows driver). Find controls by `AutomationId`.
3. Test each supported Windows version, CPU architecture, display scale, and input method.
4. Test denied access, file permission failures, a lost network, and interrupted work.
5. Test administrative actions as a standard user.
6. Follow the checks in [accessibility.md](accessibility.md).
7. Test install, update, and uninstall with the final signed package. Check each signature with `signtool verify`.

## Performance

1. Measure startup time, memory, idle CPU, UI responsiveness, and disk I/O.
2. Use Windows Performance Recorder and Analyzer, or the Visual Studio profiler.
3. Compare the results with the project targets.

## Records

Record the hardware, the Windows versions, the build tools, the commit, the commands, and the results.

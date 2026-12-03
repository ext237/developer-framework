# Windows app review checks

Run these with the checks in [security.md](security.md) and the `csharp` review checks.

- The UI stack, Windows versions, and architectures are recorded.
- Views contain no business or authorization logic.
- Slow work does not run on the UI thread.
- Loading, empty, error, denied, and retry states are shown.
- Controls have automation names. Keyboard use, contrast themes, and scaling work.
- Colors and brushes come from theme resources.
- XAML, code-behind, and class names match.
- New DLLs, packages, and installer parts are approved.
- Release files are signed and timestamped.
- Tests and accessibility checks ran. The results are recorded.

---
name: windows-apps
description: Standards for Windows desktop apps and local helpers - choosing WinUI, WPF, Windows Forms, or Win32, MVVM and XAML layout, accessibility with UI Automation, high contrast and scaling, local trust boundaries, elevation, DLL loading, DPAPI and Credential Manager, MSIX and installers, Authenticode signing, updates, and testing. Use when creating, changing, reviewing, testing, or releasing a Windows desktop app, tray app, service, or installer.
license: MIT
metadata:
  author: "Joe Lippeatt"
  copyright: "Copyright (c) 2026 Joe Lippeatt"
  source: "https://github.com/ext237/developer-framework"
  notice: "Keep the license and copyright notice in each copy of this skill."
---

# Windows apps

Use this skill with the `csharp` skill for C# code. Use the `powershell` and `cli` skills for installed command-line tools. Use the `ui-design` skill for layout and color.

## Always apply

1. Record the supported Windows versions, CPU architectures (x64, Arm64), and the UI stack: WinUI 3, WPF, Windows Forms, or Win32.
2. Keep the project's UI stack. Do not move to a new stack only because it is newer.
3. Keep UI code apart from business and authorization services. Use MVVM for XAML apps.
4. Keep file, network, and database work off the UI thread.
5. Show the loading, empty, error, denied, and retry states.
6. Use native controls with UI Automation names. Support keyboard-only use, screen readers, high contrast (contrast themes), and display scaling.
7. Treat files, registry values, arguments, named pipe and other IPC messages, and protocol activations as untrusted.
8. The server checks each protected request. The Windows login does not replace that check.
9. For a denied user, show the control state that the UX specifies. Make any required explanation available to keyboard and screen-reader users.
9. Do not ask for administrator rights unless a reviewed feature needs them.
10. Protect local secrets with DPAPI or Credential Manager. Never in plain files or the registry.
11. Sign each release file with Authenticode, with a protected key.
12. Do not add a DLL, NuGet package, runtime, or installer part without human approval.

## Read more only when needed

| When the task involves | Read |
| --- | --- |
| UI stacks, XAML, MVVM, threads, layout, themes | [references/ui.md](references/ui.md) |
| Accessibility: UI Automation, keyboard, contrast themes, scaling | [references/accessibility.md](references/accessibility.md) |
| Local trust, elevation, DLL loading, IPC, secrets, local HTTP | [references/security.md](references/security.md) |
| MSIX, installers, signing, updates | [references/packaging.md](references/packaging.md) |
| Names, solution layout, assets, data locations | [references/coding-style.md](references/coding-style.md) |
| Writing or running tests, performance | [references/testing.md](references/testing.md) |
| Reviewing an app change or a release | [references/review.md](references/review.md) and [references/security.md](references/security.md) |

## Tools and files

- [tools.json](tools.json): the Windows App SDK, Accessibility Insights, SignTool, and the MSIX tools.

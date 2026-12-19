# Native app task example

Use the [task template](../assets/task-template.md). Describe the native view, model, and test target in the task.

| Task field | Example |
| --- | --- |
| Current state | `Sources/Clerk/Views/ExportView.swift` displays the export actions. |
| Changes | Update `Sources/Clerk/Views/ExportView.swift` to show the state from `ExportViewModel`. |
| Access | The view uses the export permission. The service checks it before it creates a file. |
| Accessibility | VoiceOver names the Export button. The keyboard reaches it after the folder picker. |
| Run | `xcodebuild test -scheme Clerk -destination 'platform=macOS' -only-testing:ClerkUITests/ExportTests/testExportButton` |

Use the project's target and test identifiers. Give exact inputs and expected results in **Acceptance tests**.

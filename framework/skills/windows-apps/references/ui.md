# Windows UI

## Choosing a stack

| Stack | Use for |
| --- | --- |
| WinUI 3 (Windows App SDK) | New apps that need the current Windows look (Fluent) |
| WPF | Existing WPF apps, and new apps that need its mature controls and third-party libraries |
| Windows Forms | Existing Windows Forms apps and simple internal tools |
| Win32 (C++) | Existing native apps, and apps that need low-level system access |

Record the choice and the reason. A change of stack needs approval.

## MVVM and XAML

1. Put the UI in XAML views, the UI state in view models, and the logic in services.
2. Use the CommunityToolkit.Mvvm source generators (`[ObservableProperty]`, `[RelayCommand]`) when the project uses the toolkit.
3. Use compiled bindings (`x:Bind`) in WinUI. Use `Binding` with a typed `DataContext` in WPF.
4. Keep code-behind for view-only behavior, such as focus and animation.
5. Use dependency injection for services, with the `Microsoft.Extensions.Hosting` host.

## Threads

1. Run slow work with `async` and `await`. Do not block the UI thread.
2. Return to the UI thread to change bound properties: `DispatcherQueue` in WinUI, `Dispatcher` in WPF.
3. Pass a `CancellationToken`, and cancel the work when the user leaves the page.

## Layout and themes

1. Use `Grid` and `StackPanel` with relative sizes. Do not use fixed pixel positions.
2. Let windows resize. Do not clip important controls at small sizes or large text.
3. Use theme resources (`ThemeResource` in WinUI, `DynamicResource` in WPF) for colors and brushes.
4. Follow the system light, dark, and contrast themes by default. A System, Light, and Dark setting follows the `ui-design` skill.
5. Name resources by role: `PrimaryButtonStyle`, not `BlueButtonStyle`.
6. Use Mica or Acrylic materials only where the `ui-design` skill allows them. They turn off in contrast themes and on battery saver.

# Windows app coding style

Use the `csharp` skill's coding style for C# code. For C++ or another language, use the project's recorded convention.
The names here are examples. Use the project's recorded convention when it has one.

## Names

1. Use `PascalCase` for views, view models, and user controls: `OrderListPage`, `OrderListViewModel`.
2. Keep the XAML `x:Class`, the code-behind class, and the file names the same.
3. Keep control names and resource keys that XAML or generated code uses.
4. Name an event handler `<Control>_<Event>`, such as `SaveButton_Click`, when the project uses code-behind events.
5. Name resources by role: `PrimaryButtonStyle`.
6. Use 4 spaces in C# and XAML.

## Solution layout

```text
src/
    Product.Desktop/
        App.xaml
        App.xaml.cs
        Package.appxmanifest
        Assets/
        Views/OrderListPage.xaml
        Views/OrderListPage.xaml.cs
        ViewModels/OrderListViewModel.cs
        Services/
        Themes/
    Product.Core/
tests/
    Product.Desktop.Tests/
    Product.Core.Tests/
```

1. Put the desktop project in `src/<Product>.Desktop/`.
2. Keep each XAML file with its code-behind file.
3. Add `Views/`, `ViewModels/`, and `Services/` only when those roles exist. A large app can group them by feature.
4. Put app icons and images in `Assets/`. Do not add a second image folder.
5. Put XAML resource dictionaries in `Themes/`.
6. Keep the package manifest and the icon paths that the project file uses.

## Data locations at run time

| Data | Location |
| --- | --- |
| User data | `%LOCALAPPDATA%\<Product>`, or the package's `LocalFolder` |
| Settings that roam | `%APPDATA%\<Product>` |
| Cache | `%LOCALAPPDATA%\<Product>\Cache`, or the package's `LocalCacheFolder` |
| Logs | `%LOCALAPPDATA%\<Product>\Logs`, or the event log for services |
| Secrets | DPAPI or Credential Manager |

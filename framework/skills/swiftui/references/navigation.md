# Navigation

1. Use `NavigationStack` for a stack of screens and `NavigationSplitView` for a sidebar layout on iPad and Mac.
2. Use `navigationDestination(for:)` with value types. Do not put a view in a navigation link.
3. Keep the navigation path in a model when deep links or state restoration need it.
4. Validate each deep link before you change the path. Check permission for the target record.
5. Use `.sheet` for a short task, and `.fullScreenCover` only when the task needs the full screen.
    Give each sheet a visible way to close it. A sheet with unsaved changes follows "Unsaved changes" in [forms.md](forms.md).
    Do not open a sheet on top of a sheet. Do not show more than one alert at the same time.
6. Keep destructive actions apart from navigation controls. Use `role: .destructive`.
7. Make focus and keyboard shortcuts predictable on iPad and Mac. Use `.keyboardShortcut` for the main commands.
8. On macOS, add menu commands with `.commands` for the main actions.
9. When permission is removed while a protected view is open, close the view or show the denied state.
10. On iPhone, use a `TabView` for 2 to 5 top-level sections. Keep the tab bar visible on the top screen of each section.
11. Keep the Back control on each pushed screen. Do not hide it to force a choice.

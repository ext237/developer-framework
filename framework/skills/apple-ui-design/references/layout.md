# Apple interface layout

**Goal:** give the developer a layout that fits the task and the target Apple platform.

## Specify a screen

1. Record the window or screen purpose and the target platforms in the UX document.
2. Describe the layout from top to bottom and leading to trailing. Name the container for each region.
3. Name controls, labels, primary and secondary actions, content alignment, and the relationship between regions.
4. Describe normal, empty, loading, partial, error, and no-permission states when applicable.
5. Describe narrow and wide sizes, scrolling, clipping prevention, and long or localized text.
6. Link an accessible mockup when spatial relationships need more detail. A mockup does not replace the text description.
7. Use the project's accepted patterns. Do not invent decorative boxes, colors, or controls for an unspecified design.

## macOS

1. Use a resizable window when the task permits. Keep controls usable at the supported minimum window size.
2. Use a sidebar or split view for navigation among collections when it helps the task. Preserve a way to reveal a hidden sidebar.
3. Put application settings in the standard Settings scene when using the SwiftUI app lifecycle. Use the menu and Command-comma.
4. Group related settings with native forms and sections. Explain consequential settings and preserve their values on failure.
5. Use native menu commands and keyboard shortcuts. Support pointer, trackpad, keyboard, and Full Keyboard Access.
6. Use system file selection and save panels. Let users choose the destination when the workflow requires it.
7. For charts, consider Swift Charts when the deployment target supports it. For hierarchical data, consider `OutlineGroup` or a native hierarchical list.
8. In an AppKit app, use native windows, Auto Layout, and `NSSplitViewController` when those fit the design. Use `NSOpenPanel` for file selection.

## iOS and iPadOS

1. Design for touch, safe areas, device rotation, and supported window sizes. Do not copy a Mac window layout unchanged.
2. Use native navigation containers and controls. Use split navigation when it fits the available space and task.
3. Support Dynamic Type on these platforms. Let labels wrap and rearrange controls when the text does not fit.
4. Choose in-app settings or system Settings integration based on the platform and the user's task.
5. Make each touch target at least 44 by 44 points. Keep content and controls inside the safe areas.
6. Use the system tab bar, navigation bar, and toolbar. Do not put a custom background or a custom bar behind them. On current OS versions, the system draws them with its own material.
7. Put the main action where a thumb reaches it. Do not put the only copy of an action in a menu.
8. On iPad, support each window size that the system gives, also a narrow window next to another app.

## Materials

1. Use the system materials, such as Liquid Glass on current OS versions, for bars and controls only. Do not put them on content.
2. Check text on each material with Reduce Transparency and Increase Contrast. Text keeps a contrast of at least 4.5 to 1.

## Previews

1. Provide a SwiftUI preview for a changed screen when the project's Xcode and deployment setup support it.
2. Use synthetic sample data and deterministic dependencies. Do not open the real user's files or access a live service.
3. Show the states the task changes. Include light and dark appearance, narrow and wide layouts, and supported large text sizes.
4. A preview is a design aid. It does not replace the milestone tests or manual accessibility review.

## Sources

- [Apple layout](https://developer.apple.com/design/human-interface-guidelines/layout)
- [Designing for macOS](https://developer.apple.com/design/human-interface-guidelines/designing-for-macos)
- [Settings](https://developer.apple.com/design/human-interface-guidelines/settings)
- [SwiftUI Settings](https://developer.apple.com/documentation/swiftui/settings)
- [Previews in Xcode](https://developer.apple.com/documentation/swiftui/previews-in-xcode)
- [File management](https://developer.apple.com/design/human-interface-guidelines/file-management)
- [Swift Charts](https://developer.apple.com/documentation/charts)
- [OutlineGroup](https://developer.apple.com/documentation/swiftui/outlinegroup)
- [AppKit split views](https://developer.apple.com/documentation/appkit/nssplitviewcontroller)
- [Open panels](https://developer.apple.com/documentation/appkit/nsopenpanel)

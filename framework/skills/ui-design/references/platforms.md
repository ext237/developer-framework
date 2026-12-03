# Native platforms

**Goal:** the design rules in this skill apply on each platform. Only the code changes. A native app uses the platform's own colors, sizes, and materials, so it follows the user's settings without extra work.

The rules in `SKILL.md` and in each reference file apply. Use this file to find the native equivalent of each web token or feature.
Check the platform's current documentation before you use a new API. Names change between releases.

## Units and sizes

| Idea | Web | Apple (SwiftUI, UIKit, AppKit) | Windows (WinUI, .NET) | Android (Compose) |
| --- | --- | --- | --- | --- |
| Layout unit | `rem` | Points | Effective pixels (epx) | `dp` |
| Text that follows the user's size | `rem` | Dynamic Type text styles, such as `.font(.body)` | Text scale factor; built-in type ramp styles | `sp` |
| Minimum touch target | 44 CSS px | 44 by 44 points | 40 by 40 epx | 48 by 48 `dp` |
| Spacing base | 4px | 4 points | 4 epx | 4 `dp` |

1. Use the platform's text styles. Do not set a fixed text size. The user's text setting must change it.
2. Keep the 4-unit spacing rhythm on each platform.

## Color roles and themes

| Role | Web token | SwiftUI | WinUI theme resource | Compose `MaterialTheme.colorScheme` |
| --- | --- | --- | --- | --- |
| Text, muted text | `--color-text`, `--color-muted` | `.primary`, `.secondary` | `TextFillColorPrimaryBrush`, `TextFillColorSecondaryBrush` | `onSurface`, `onSurfaceVariant` |
| Page, card | `--color-background`, `--color-surface` | `Color(.systemBackground)`, `Color(.secondarySystemBackground)` | `SolidBackgroundFillColorBaseBrush`, `CardBackgroundFillColorDefaultBrush` | `surface`, `surfaceContainer` |
| Accent | `--color-accent` | `.accentColor`, `.tint` | `AccentFillColorDefaultBrush` | `primary`, `onPrimary` |
| Danger | `--color-danger` | `.red` | `SystemFillColorCriticalBrush` | `error`, `onError` |
| Warning, success | `--color-warning`, `--color-success` | `.orange`, `.green` | `SystemFillColorCautionBrush`, `SystemFillColorSuccessBrush` | Custom roles in the theme |

1. Use the system's named colors. They change with the theme and with increased contrast.
2. Give each brand color a light and a dark value. Use an asset catalog color, a WinUI theme dictionary, or a Compose color scheme.
3. Do not test for the theme and pick a color in code. Let the named color resolve.

## Follow the system theme

| Platform | Follows the system by default | App choice: System, Light, Dark |
| --- | --- | --- |
| Web | `color-scheme: light dark` and `light-dark()` | A class on the root element. See the `ui-components` skill's theme switch. |
| SwiftUI | Yes | `.preferredColorScheme(nil)`, `.light`, or `.dark` on the root view |
| AppKit | Yes | `NSApp.appearance = nil`, or a named `NSAppearance` |
| WinUI | Yes | `RequestedTheme` on the root element: `Default`, `Light`, or `Dark` |
| Compose | When the theme uses `isSystemInDarkTheme()` | `AppCompatDelegate.setDefaultNightMode()` with `MODE_NIGHT_FOLLOW_SYSTEM`, `NO`, or `YES` |
| Electron | `nativeTheme.themeSource = "system"` | Set `themeSource` to `"system"`, `"light"`, or `"dark"` |

1. Give the same three choices on each platform. System is the default.
2. Save the choice in the platform's settings store. Apply it before the first window shows.

## Glass and elevation

| Idea | Web | Apple | Windows | Android |
| --- | --- | --- | --- | --- |
| Glass | `backdrop-filter` | Materials, such as `.ultraThinMaterial`; `glassEffect()` on releases with Liquid Glass | Acrylic for menus and flyouts; Mica for the window background | No backdrop blur in Compose. Use a solid or a tinted surface. |
| Elevation | `--shadow-*` tokens | Grouped backgrounds and materials; `.shadow` for floating items | `ThemeShadow` with a z translation | Tonal surfaces: `surfaceContainerLow` to `surfaceContainerHighest` |

1. Use the platform's material, not a custom blur. The system then handles reduced transparency and contrast.
2. On Android and in the dark theme on each platform, show height with a lighter surface first.

## User settings

| Setting | Web | Apple | Windows | Android |
| --- | --- | --- | --- | --- |
| Dark theme | `prefers-color-scheme` | `colorScheme` environment value | `ActualTheme` | `isSystemInDarkTheme()` |
| Reduced motion | `prefers-reduced-motion` | `accessibilityReduceMotion` | `UISettings.AnimationsEnabled` | Animator duration scale is 0 |
| Reduced transparency | `prefers-reduced-transparency` | `accessibilityReduceTransparency` | `UISettings.AdvancedEffectsEnabled` | No setting. Use solid surfaces. |
| More contrast | `prefers-contrast: more` | `colorSchemeContrast` | Contrast themes | High-contrast text setting |
| Forced colors | `forced-colors: active` | None | Contrast themes replace the colors | None |

1. Read each setting from the platform, and follow it. Do not add an app setting that overrides an accessibility setting.
2. Test each screen with each setting turned on in the system settings.

## Tests

1. Change the system theme while the app is open. The app follows at once when its choice is System.
2. Set the largest text size. Text grows, and nothing is cut off.
3. Turn on reduced motion, reduced transparency, and more contrast. Each one changes the app.
4. Run the platform's accessibility checker: Accessibility Inspector, Accessibility Insights for Windows, or Accessibility Scanner on Android.

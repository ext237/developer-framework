# Color roles and themes

**Goal:** each color has one job, each theme meets the contrast rules, and the product follows the user's theme and contrast settings.

## Roles

Name each color for its job, not its value. The `css` skill's `assets/tokens-template.css` has these roles.

| Role | Tokens | Use |
| --- | --- | --- |
| Text | `--color-text`, `--color-muted` | Body text, then secondary text |
| Surfaces | `--color-background`, `--color-surface`, `--color-surface-sunken`, `--color-surface-overlay` | The page, cards, wells, and menus or dialogs |
| Edges | `--color-border`, `--color-divider` | Control edges (3:1), then decorative lines |
| Action | `--color-accent`, `--color-on-accent`, `--color-focus` | Primary actions, links, selection, focus |
| State | `--color-hover`, `--color-selected` | Hover and selected backgrounds |
| Status | `--color-danger`, `--color-warning`, `--color-success`, `--color-info` | Only for their meaning |

1. A component uses role tokens only. It does not use a palette value, such as `--blue-600`.
2. Each text role has a matching background role. Check each pair, not each color alone.
3. Use `--color-divider` only for lines that are not the edge of a control. A control edge uses `--color-border`.

## Themes

```css
:root {
    color-scheme: light dark;
    --color-text: light-dark(#1a1a1a, #e8eaed);
    --color-background: light-dark(#fff, #121418);
}

/* A theme choice in the app overrides the system setting. */
:root.light-mode { color-scheme: light; }
:root.dark-mode { color-scheme: dark; }
```

1. Set `color-scheme`. The browser then draws scrollbars and native form controls in the same theme.
2. Use `light-dark()` for each color token. It works in each current browser. Write color values only in the tokens file. Components use the tokens, so they need no dark theme rules.
3. Use `@media (prefers-color-scheme: dark)` only for values that are not colors, such as an image or a shadow size.
4. Follow the system theme by default. No class on the root element means System.
5. When the app has a theme choice, give three options: System, Light, and Dark. Use the theme switch in the `ui-components` skill.
6. Put the class on the root element, not on `body`. Then the page background and the scrollbars change too.
7. Add `<meta name="color-scheme" content="light dark">`. The browser then draws the system theme before the CSS loads.
8. Some code draws colors with JavaScript, such as a canvas chart or a map. It reads the theme and redraws when it changes. Listen for the `themechange` event from the theme switch, or for `change` on `matchMedia("(prefers-color-scheme: dark)")`.

## Dark theme

The default is a light and a dark theme. When the project's **Dark theme** choice is "No", set `color-scheme: light`, use one value for each color token, and do not add the theme switch.

1. Do not use pure black for the background. Use a dark gray, such as `#121418`. Pure black with white text causes glare.
2. Do not use pure white for body text. Use a light gray, such as `#e8eaed`.
3. Lower the saturation of the accent and status colors. Saturated colors vibrate on a dark background.
4. Make raised surfaces lighter, not darker. See [elevation.md](elevation.md).
5. Do not invert the light theme. Choose each dark value, then check its contrast.
6. Give images and illustrations a dark version when they have a white background.

## Build a palette

1. Use OKLCH to make shades of one color: `oklch(lightness chroma hue)`. Equal steps in lightness look equal to the eye.
2. Keep the hue the same across the shades. Change the lightness, and lower the chroma at the light and dark ends.
3. Make component colors with `color-mix(in oklch, var(--color-accent) 12%, var(--color-surface))`. They then follow the theme.
4. Write the final tokens in any format. Check each pair with a contrast checker.
5. `contrast-color(var(--color-accent))` returns black or white text for a color. It became Baseline in April 2026. Add a `@supports` fallback for older browsers.

## Contrast

| Item | Minimum ratio (WCAG 2.2 AA) |
| --- | --- |
| Body text, labels, placeholder text that gives information | 4.5:1 |
| Text 24px or larger, or 18.66px bold or larger | 3:1 |
| Control edges, icons that carry meaning, focus outlines, chart shapes | 3:1 against each neighbor color |
| Disabled controls, decoration, logos | No minimum. Show the disabled state with a word, an icon, or a pattern, not with a lighter color only. |

1. WCAG 2.2 is the legal and contract standard in 2026. WCAG 3 and its contrast method (APCA) are drafts. Use APCA only as an extra check, not to pass a lower ratio.
2. Check text on its real background, including glass, images, gradients, and hover colors.
3. Aim for 7:1 for body text when the brand permits it. It helps users with low vision.

## User settings

```css
@media (prefers-contrast: more) {
    :root {
        --color-muted: var(--color-text);
        --color-divider: var(--color-border);
    }
}

@media (forced-colors: active) {
    .card { border: 1px solid CanvasText; }
}
```

1. With `prefers-contrast: more`, make muted text and lines stronger, and remove transparency.
2. With forced colors, the system replaces the colors. Keep a real border on each control and card. A shadow or a background color alone disappears.
3. Use system color keywords, such as `CanvasText` and `Highlight`, inside `forced-colors` rules only.

## Tests

1. Run axe in each theme. It checks the contrast of text.
2. Check control edges, icons, and focus outlines at 3:1 with a contrast checker. Axe does not check them.
3. Set the system to dark, then to light, while the page is open. The page follows at once. Choose a theme in the app. It overrides the system.
4. Reload the page in the dark theme. It does not flash light first.
5. Turn on increased contrast and forced colors in the system settings. Each control has a visible edge.

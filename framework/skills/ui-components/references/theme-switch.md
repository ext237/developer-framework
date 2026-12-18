# Theme switch

**Goal:** the user picks System, Light, or Dark. System follows the computer's setting, also when it changes while the page is open. The page never flashes the wrong theme.

Files: [theme-head.html](../assets/theme-switch/theme-head.html), [theme-switch.html](../assets/theme-switch/theme-switch.html), [theme-switch.css](../assets/theme-switch/theme-switch.css), and [theme-switch.js](../assets/theme-switch/theme-switch.js).
The theme colors come from the `css` skill's tokens template. The color rules are in the `ui-design` skill's `references/color-themes.md`.

Use this component only when the project's **Dark theme** choice is "Yes".

## How it works

| Choice | Root element class | Saved value | `color-scheme` |
| --- | --- | --- | --- |
| System | None | None | `light dark`: the computer's setting |
| Light | `light-mode` | `light` | `light` |
| Dark | `dark-mode` | `dark` | `dark` |

1. Each color token uses `light-dark()`. The class only changes `color-scheme`, so each token changes with it. There is no second stylesheet.
2. Put the code in `theme-head.html` first in `<head>`. It applies a saved choice before the first paint.
3. Put the switch where users expect settings: the account menu, the settings page, or the page footer.
4. The class names are examples. Use the project's recorded names, and change the CSS, the head script, and the JavaScript together.

## Rules

1. Give three choices. A two-way toggle cannot go back to System.
2. Make System the default. Do not save it. A user with no saved value follows the computer.
3. Show a text name for each choice. With `theme-switch--icons`, the names stay for screen readers. Add a tooltip from the tooltip component.
4. Keep the native radio buttons. They give the keyboard model: Tab to the group, then the arrow keys.
   Give each switch on one page its own radio `name`. The script keeps the switches in step.
5. Show the selected choice with a raised surface and bold text, not with color only.
6. Apply the change at once. Do not reload the page.
7. When the page has a content security policy, add the head script's hash or a nonce to `script-src`.
8. Code that draws colors with JavaScript listens for the `themechange` event and redraws. The event gives `detail.dark`.
9. A server-rendered app can save the choice in a cookie and write the class into the HTML. Then the head script is not necessary.

## Tests

1. With no saved choice, set the computer to dark, then to light, with the page open. The page follows at once.
2. Choose Dark, and reload. The page shows dark from the first paint, with no light flash.
3. Choose Dark with the computer in light, and the reverse. The choice wins.
4. Choose System. The saved value is removed, and the page follows the computer.
5. Change the choice in one tab. The other open tabs follow.
6. Use only a keyboard. Tab reaches the group, and the arrow keys change the choice.
7. With a screen reader, the group reads "Theme", and each choice reads its name and its state.
8. Block storage in the browser. The switch works until the page closes, with no error.
9. Run axe with each choice, and check the selected style in forced colors mode.

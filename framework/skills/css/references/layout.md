# Layout, spacing, and controls

**Goal:** similar screens look the same, because each value comes from one shared token.

## Tokens

1. Start from [../assets/tokens-template.css](../assets/tokens-template.css). Keep tokens in one `tokens.css` file.
   Copy [../assets/base-template.css](../assets/base-template.css) to `base.css` for the element styles that use the tokens.
2. Name a token for its purpose: `--field-gap`, `--color-danger`. Do not name it for its value: `--blue-500`.
3. Do not make a second token with the same meaning as an existing token.
4. Make component tokens from the shared scale: `--card-padding: var(--space-4);`.
5. Check contrast against the actual background, including transparent layers.

## Spacing

Use one spacing scale: 0.25, 0.5, 0.75, 1, 1.5, 2, 2.5, 3, and 4rem.
Each token number is the size in quarter-rems: `--space-4` is 1rem, and `--space-16` is 4rem.

1. Use padding for space inside a component. Use the parent's `gap` for space between components.
2. Text in normal flow uses the heading and paragraph margins from `base-template.css`. See [typography.md](typography.md).
3. A grid or flex component that uses `gap` sets its text margins to zero with its own class.
4. Do not add a child margin and a parent gap together, unless you want the sum.
5. Use logical properties, such as `padding-inline` and `margin-block-start`.
6. Keep the reading width of text (`--measure`) separate from the width of the page grid.

Choose the space by the relationship between the two items:

| Space between | Narrow screen | Wide screen |
| --- | --- | --- |
| An icon and its label | `--space-2` | `--space-2` |
| A label and its field | `--space-1` to `--space-2` | `--space-1` to `--space-2` |
| Two buttons | `--space-2` | `--space-2` |
| Two related fields, or two cards | `--space-4` | `--space-4` |
| The card edge and its content | `--space-4` | `--space-6` |
| The screen edge and the main content | `--space-4` | `--space-6` to `--space-8` |
| Two major page sections | `--space-8` | `--space-12` to `--space-16` |

Change related tokens together. Do not adjust one form by hand.

## Grid classes

Use the project's layout system when it has one. If not, make one small grid with a project prefix, such as `app-`:

```css
.app-grid { display: grid; grid-template-columns: minmax(0, 1fr); gap: var(--field-gap); }

@media (width >= 48rem) {
  .app-grid--2 { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .app-grid--3 { grid-template-columns: repeat(3, minmax(0, 1fr)); }
  .app-span--2 { grid-column: span 2; }
  .app-span--full { grid-column: 1 / -1; }
}
```

1. Use one column on narrow screens. Keep the HTML order the same as the visual order.
2. Use `minmax(0, 1fr)` for equal columns, so long words do not stretch a column.
3. Do not mix two grid systems in one project.
4. Use container queries only when a component must respond to its own width.

## Corner radius

Choose the padding first. Then calculate the inner radius, so nested corners share one center:

**Inner radius = max(0, outer radius - inset)**

1. Measure the inset from the outer edge of the parent border to the outer edge of the child.
2. Example: a 16px outer radius with 8px padding gives an 8px inner radius. With a 1px parent border, the inner radius is 7px.
3. Apply the formula to an image or panel that follows the edge of its container.
4. A separate control inside a card, such as a button, keeps its own radius.

## Buttons

Set the size apart from the color, so a primary and a secondary button in one row line up.

| Class | Font size / line height | Minimum height | Padding (block / inline) | Radius |
| --- | --- | ---: | --- | ---: |
| `.button--small` | 0.875rem / 1.4 | 2.25rem | 0.375rem / 0.75rem | 0.375rem |
| `.button` (medium) | 1rem / 1.4 | 2.75rem | 0.5rem / 1rem | 0.5rem |
| `.button--large` | 1.125rem / 1.4 | 3.25rem | 0.75rem / 1.5rem | 0.5rem |

1. Use medium for normal actions, small for dense toolbars, and large for the main call to action.
2. Use `box-sizing: border-box` and `min-block-size`, not a fixed height. Let labels wrap and buttons grow with zoom.
3. Give icon-only controls and touch controls a target of at least 2.75rem. A 1 to 1.25rem icon can sit inside it.
4. Give each variant a visible focus indicator.

## Form fields

1. Give labels, fields, and selects one shared style. Add named variants for different jobs.
2. Make fields at least `2.75rem` high. Use one border radius.
3. Set the outer margin of controls to zero. Use the parent's `gap`.
4. Let long labels and translated text wrap. Do not cut them off.
5. Style each state: hover, focus, active, disabled, error, and loading.
6. Use `font-size: max(1rem, 16px);` for mobile fields.
7. Add `min-width: 0` to flexible fields, so they do not overflow narrow screens.

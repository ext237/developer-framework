# Layout, tokens, and controls

**Goal:** similar screens look the same, because each value comes from one shared token.

## Tokens

1. Start from [../assets/tokens-template.css](../assets/tokens-template.css). Keep tokens in one `tokens.css` file.
2. Name a token for its purpose: `--field-gap`, `--color-danger`. Do not name it for its value: `--blue-500`.
3. Do not make a second token with the same meaning as an existing token.
4. Make component tokens from the shared scale: `--card-padding: var(--space-4);`.
5. Check contrast against the actual background, including transparent layers.

## Spacing

1. Use padding for space inside a component. Use the parent's `gap` for space between components.
2. Set the margins of headings and paragraphs to zero inside interface components. Use `gap`.
3. Keep a separate prose style for long text, such as articles. Prose keeps its margins.
4. Do not add a child margin and a parent gap together, unless you want the sum.

Use these values unless the project sets other values:

| Space between | Token |
| --- | --- |
| A heading and its description | `--space-2` |
| A label and its field | `--space-2` |
| Two buttons | `--space-2` |
| Two fields | `--space-4` |
| A section heading and its fields | `--space-4` |
| The card edge and its content | `--space-4` |
| Two sections | `--space-6` |

Change related tokens together. Do not adjust one form by hand.

## Grid classes

Use the project's layout system when it has one. If not, make one small grid with a project prefix, such as `app-`:

```css
.app-grid { display: grid; grid-template-columns: minmax(0, 1fr); gap: var(--field-gap); }

@media (min-width: 48rem) {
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

## Buttons and form fields

1. Give buttons, labels, fields, and selects one shared style. Add named variants for different jobs.
2. Make controls at least `2.75rem` (44 px) high. Use one border radius.
3. Set the outer margin of controls to zero. Use the parent's `gap`.
4. Let long labels and translated text wrap. Do not cut them off.
5. Style each state: hover, focus, active, disabled, error, and loading.
6. Use `font-size: max(1rem, 16px);` for mobile fields.
7. Add `min-width: 0` to flexible fields, so they do not overflow narrow screens.

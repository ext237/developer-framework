# Flexbox and Grid layouts

**Goal:** each layout uses Flexbox or Grid and adapts to the screen width. The HTML order stays the same as the visual order.

The class names below are examples. Use the project's names when it has a convention.
Copy [../assets/layout-template.css](../assets/layout-template.css) for the examples as reusable classes.

## Choose Flexbox or Grid

| Use | When | Examples |
| --- | --- | --- |
| Flexbox | Items go in one direction, and their own size sets the space they take. | A button row, a toolbar, tags, an icon beside a label, a navigation bar |
| Grid | Items line up in rows and columns, or the container sets the sizes. | A page layout, a card grid, a form with columns, a dashboard |

When both work, use the simpler one. Do not nest many flex containers to fake a grid.

## Do not use

| Do not use | For | Use |
| --- | --- | --- |
| `<table>` | Page or form layout | Grid. Tables are for data with rows and column headers only. |
| `<iframe>` | Page structure, such as a sidebar or a header | Normal HTML with Grid. Iframes are for third-party content only, such as a video or a map. |
| `float` | Columns | Grid or Flexbox. Use `float` only to wrap text around an image. |
| `position: absolute` | Normal layout | Grid or Flexbox. Use it only for overlays, badges, and tooltips. |
| Fixed widths in `px` | Columns and cards | `fr`, `%`, `minmax()`, and `max-inline-size` |
| Spacer elements, `&nbsp;`, `<br>` | Space | `gap`, padding, and margins |

## Common layouts

### Stack: items in a column with even space

```css
.stack { display: flex; flex-direction: column; gap: var(--space-4); }
```

### Cluster: a row that wraps

For buttons, tags, and toolbars.

```css
.cluster { display: flex; flex-wrap: wrap; align-items: center; gap: var(--space-2); }
```

### Sidebar: a fixed-width side and a flexible main area

The two parts sit side by side when there is space, and stack when there is not. No media query is needed.

```css
.with-sidebar { display: flex; flex-wrap: wrap; gap: var(--space-6); }
.with-sidebar > :first-child { flex-basis: 16rem; flex-grow: 1; }
.with-sidebar > :last-child { flex-basis: 0; flex-grow: 999; min-inline-size: 60%; }
```

### Auto grid: cards that fill each row

Each card is at least 16rem wide. The grid fits as many columns as the width allows.

```css
.auto-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(min(16rem, 100%), 1fr));
    gap: var(--space-4);
}
```

### Center: content with a maximum width in the middle

```css
.center { box-sizing: content-box; max-inline-size: 70rem; margin-inline: auto; padding-inline: var(--page-padding); }
```

### Page: header, main, and footer, with the footer at the bottom

```css
.page { display: grid; grid-template-rows: auto 1fr auto; min-block-size: 100vh; }
```

### Column grid: fixed column counts at named widths

Use this when a design needs exact columns, such as a two-column form.

```css
.columns { display: grid; grid-template-columns: minmax(0, 1fr); gap: var(--field-gap); }

@media (width >= 48rem) {
    .columns--2 { grid-template-columns: repeat(2, minmax(0, 1fr)); }
    .columns--3 { grid-template-columns: repeat(3, minmax(0, 1fr)); }
    .span-2 { grid-column: span 2; }
    .span-full { grid-column: 1 / -1; }
}
```

## Rules

1. Use `gap` for space between items. Do not put margins on the items.
2. Set `min-inline-size: 0` on flex and grid items that hold long text or wide content. Without it, they overflow.
3. Use `minmax(0, 1fr)`, not `1fr`, for equal columns. A long word can stretch a `1fr` column.
4. Let rows wrap: `flex-wrap: wrap`, or `auto-fill` in Grid.
5. Keep the HTML order the same as the visual order. Do not use `order` or grid placement to move content to another reading position.
6. Prefer layouts that adapt without media queries, such as the sidebar and the auto grid.
7. Use container queries when a component must respond to its own width, not the screen width.
8. Use one layout system in a project. Do not mix two grid class systems.
9. Test each layout at 320 CSS pixels wide and at 200% zoom.

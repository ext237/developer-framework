# Flexbox and Grid layouts

**Goal:** each layout uses Flexbox or Grid and adapts to the screen width. The HTML order stays the same as the visual order.

Copy [../assets/layout-template.css](../assets/layout-template.css) for these layouts as reusable classes.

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

| Layout | Use it for | Classes |
| --- | --- | --- |
| Stack | Items in a column with even space | `.stack` |
| Cluster | A row that wraps: buttons, tags, and toolbars | `.cluster` |
| Sidebar | A fixed-width side and a flexible main area. The two parts stack when there is not sufficient space. No media query is needed. | `.with-sidebar` |
| Auto grid | Cards that fill each row. Each card is at least 16rem wide. | `.auto-grid` |
| Center | Content with a maximum width in the middle | `.center` |
| Page | Header, main, and footer, with the footer at the bottom | `.page` |
| Column grid | Exact columns, such as a two-column form. One column below 48rem. | `.columns`, `.columns--2`, `.columns--3`, `.span-2`, `.span-full` |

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

# Elevation and shadows

**Goal:** the user sees which surface is above another. Height shows how temporary a surface is: higher surfaces close sooner.

## Levels

| Level | Surface | Shadow token | Dark surface token | Examples |
| --- | --- | --- | --- | --- |
| 0 | Page | none | `--color-background` | The page, a flat section |
| 1 | Raised | `--shadow-1` | `--color-surface` | Cards, table containers |
| 2 | Floating | `--shadow-2` | `--color-surface` | A sticky header, a dragged item, a card on hover |
| 3 | Overlay | `--shadow-3` | `--color-surface-overlay` | Menus, popovers, tooltips, a select list |
| 4 | Modal | `--shadow-4` | `--color-surface-overlay` | Dialogs, drawers |

The tokens are in the `css` skill's `assets/tokens-template.css`.

1. Use the level for the surface's role. Do not raise a surface only to make it stand out.
2. Use one light source, above the screen. Each shadow falls down, with a positive y offset and no x offset.
3. Make each shadow two layers: a small, sharp layer near the edge and a large, soft layer below it.
4. A higher level has a larger offset and blur. Do not make it darker.
5. Use levels 0 and 1 for most of the screen. Many raised surfaces flatten the hierarchy.
6. Put a card on a background that is different from the card, or give it a border. A shadow alone is weak.

## Dark theme

A shadow is hard to see on a dark background. Show height with the surface color first.

1. Make a higher surface lighter in the dark theme: `--color-surface` for levels 1 and 2, `--color-surface-overlay` for 3 and 4.
2. Keep the shadow. The tokens make it stronger in the dark theme with `light-dark()`.
3. Add a 1px border with `--color-divider` to overlays and dialogs in the dark theme.

## Layers

1. Put dialogs in the top layer with `<dialog>` and `showModal()`. Put menus and tooltips in the top layer with the Popover API. They need no `z-index`.
2. For other stacked content, use the layer tokens: `--layer-sticky`, `--layer-dropdown`, `--layer-toast`.
3. Do not use a large number, such as `z-index: 9999`. Add a token when a new layer is necessary.
4. Darken the page behind a modal dialog with `::backdrop`. Do not darken the page for a menu.

## Forced colors

Shadows disappear in forced colors mode. Give each raised surface a border:

```css
@media (forced-colors: active) {
    .card,
    .menu,
    dialog { border: 1px solid CanvasText; }
}
```

## Tests

1. Check each level in the light and the dark theme. A person can name which surface is higher.
2. Open a menu over a card, and a dialog over the menu. Each surface is above the one below it.
3. Turn on forced colors. Each raised surface keeps a visible edge.
4. Search the CSS for `z-index` values that are not tokens. Each one has a reason.

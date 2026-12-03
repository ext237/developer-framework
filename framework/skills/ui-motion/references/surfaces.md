# Glass and glowing surfaces

**Goal:** a translucent or glowing panel looks distinct, and its text stays readable on each background.

These effects are static. They do not move.

## Glass

```css
.glass {
  border: 1px solid rgb(255 255 255 / 18%);
  border-radius: var(--radius-lg);
  background: var(--glass-fallback, #182433);
  color: var(--glass-text, #fff);
}
@supports (backdrop-filter: blur(1px)) {
  .glass {
    background: var(--glass-tint, rgb(24 36 51 / 65%));
    backdrop-filter: blur(12px);
  }
}
@media (prefers-reduced-transparency: reduce) {
  .glass { background: var(--glass-fallback, #182433); backdrop-filter: none; }
}
@media (forced-colors: active) {
  .glass { border-color: CanvasText; background: Canvas; color: CanvasText; backdrop-filter: none; }
}
```

1. Set a solid background first. Add the blur only when the browser supports it.
2. Put the transparency on the background color. Do not use `opacity` on the panel, because that also fades the text.
3. Check the text contrast on the lightest, the darkest, and the busiest background that can be behind the panel. If the contrast is too low, make the tint less transparent.
4. Do not animate the blur. Do not put a blurred panel inside another blurred panel.
5. Check the page speed on a low-cost phone. A blur over a large area can slow scrolling.

## Glowing edge

```css
.glow {
  border: 1px solid rgb(255 255 255 / 30%);
  border-radius: var(--radius-lg);
  box-shadow:
    inset 0 1px 0 rgb(255 255 255 / 22%),
    inset 0 0 8px rgb(255 255 255 / 8%),
    0 0 12px var(--glow-color, rgb(255 180 120 / 12%));
}
@media (forced-colors: active) {
  .glow { border-color: CanvasText; box-shadow: none; }
}
```

1. Use a real border. The glow adds to it.
2. Choose the glow color from the project's palette.
3. Do not show an active or selected state with the glow only. Keep the project's focus outline.
4. Add the glow to the panel's existing shadows. Do not remove them.

## Tests

1. Check the text contrast on each background in the design.
2. Turn off `backdrop-filter` in DevTools. The panel is solid and readable.
3. Turn on reduced transparency and forced colors. The panel is solid, with a visible border.
4. Tab through the panel. Each focus outline is visible against the glass and the glow.

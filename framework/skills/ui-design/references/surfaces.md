# Glass and glowing surfaces

**Goal:** a translucent or glowing panel looks distinct, and its text stays readable on each background, for each user setting.

Use these effects on a few surfaces only: navigation bars, toolbars, overlays, and one featured card. Content stays on solid surfaces.

## Glass

Build the panel in three steps. Each step works alone.

```css
/* Step 1: solid and readable in each browser and each setting. */
.glass {
    border: 1px solid var(--glass-edge, rgb(255 255 255 / 18%));
    border-radius: var(--radius-lg);
    background: var(--color-surface-overlay);
    color: var(--color-text);
}

/* Step 2: frosted glass where the browser supports it. */
@supports (backdrop-filter: blur(1px)) {
    .glass {
        background: color-mix(in oklch, var(--color-surface-overlay) 72%, transparent);
        backdrop-filter: blur(12px) saturate(140%);
    }
}

/* Step 3: back to solid for users who ask for it. */
@media (prefers-reduced-transparency: reduce), (prefers-contrast: more) {
    .glass {
        background: var(--color-surface-overlay);
        backdrop-filter: none;
    }
}

@media (forced-colors: active) {
    .glass {
        border-color: CanvasText;
        backdrop-filter: none;
    }
}
```

1. Set a solid background first. Add the blur only inside `@supports`.
2. Put the transparency on the background color with `color-mix()`. Do not use `opacity` on the panel, because it also fades the text.
3. Use a blur from 8px to 16px. A blur of 20px or more costs speed and does not help reading.
4. Keep 65% or more of the surface color in the mix. Check the text contrast on the lightest, the darkest, and the busiest content that can scroll behind it.
5. `prefers-reduced-transparency` works in Chromium browsers only in 2026. Safari and Firefox ignore it. Step 1 and the contrast check must make the panel readable without it.
6. Do not put glass on glass. Do not animate the blur.
7. Keep the blurred area small. A full-screen blur slows scrolling on low-cost phones.
8. Give the glass a 1px edge. The edge shows the panel's shape when the content behind it is plain.

## Glowing edge

A glow marks one featured or active surface. It is decoration, not a state signal.

```css
.glow {
    border: 1px solid color-mix(in oklch, var(--glow-color, var(--color-accent)) 45%, var(--color-border));
    border-radius: var(--radius-lg);
    box-shadow:
        var(--shadow-1),
        0 0 0 1px color-mix(in oklch, var(--glow-color, var(--color-accent)) 20%, transparent),
        0 0 16px color-mix(in oklch, var(--glow-color, var(--color-accent)) 22%, transparent);
}

@media (forced-colors: active) {
    .glow {
        border-color: CanvasText;
        box-shadow: none;
    }
}
```

1. Use a real border. The glow adds to it.
2. Take the glow color from the accent or the palette. Do not use a status color, unless the glow shows that status.
3. Keep the surface's elevation shadow, and add the glow after it.
4. Do not show a selected, active, or focus state with the glow only. Keep the project's focus outline and selection style.
5. Use one glowing surface on a screen. Two glows compete.
6. The glow is weak on a light background. Use it mainly in the dark theme, or make it a stronger border in the light theme.

## Moving glow

A light that moves around the edge takes more attention than each other signal. Use it only for one item that needs attention now, such as a running task.

```css
@property --glow-angle {
    syntax: "<angle>";
    inherits: false;
    initial-value: 0deg;
}

/* A ring of light on the edge. The mask removes the middle, so the content stays clear. */
.glow--moving {
    position: relative;
}

.glow--moving::before {
    position: absolute;
    inset: -1px;
    padding: 2px;
    border-radius: inherit;
    background: conic-gradient(from var(--glow-angle), transparent 70%, var(--glow-color, var(--color-accent)));
    content: "";
    pointer-events: none;
    mask:
        linear-gradient(#000 0 0) content-box exclude,
        linear-gradient(#000 0 0);
    animation: glow-turn 4s linear infinite;
}

@keyframes glow-turn {
    to { --glow-angle: 360deg; }
}

@media (prefers-reduced-motion: reduce) {
    .glow--moving::before { animation: none; }
}
```

1. The `ui-motion` rules apply. Stop the movement when the task ends. Do not loop it as decoration.
2. Under reduced motion, show the static glow.
3. Set `inherits: false` on the registered angle. The browser then does less work.
4. Do not put `overflow: hidden` on the surface. It cuts off the glow.
5. Keep the mask. Without it, the gradient covers the content.

## Tests

1. Check the text contrast with the lightest, the darkest, and the busiest content behind the glass.
2. Turn off `backdrop-filter` in DevTools. The panel is solid and readable.
3. In Chrome, turn on reduced transparency and increased contrast. The glass is solid.
   Headless Chromium in Playwright reports reduced transparency by default. To test the glass, set `prefers-reduced-transparency` to `no-preference` with the CDP command `Emulation.setEmulatedMedia`.
4. Turn on forced colors. The panel has a visible border and no glow.
5. Tab through the panel. Each focus outline is visible against the glass and the glow.
6. Scroll a long page behind the glass on a low-cost phone, or with CPU slowdown in DevTools. Scrolling stays smooth.

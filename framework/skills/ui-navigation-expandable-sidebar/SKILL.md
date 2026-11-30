---
name: ui-navigation-expandable-sidebar
description: Design a compact icon navigation rail with an optional expanded sidebar. Use only for an approved interface scope.
---

# Navigation Expandable Sidebar

## Scope

Use this optional skill only when the project owner selects it for the affected component. Follow the installed accessibility, coding, and design standards. Do not activate other design skills automatically. Use existing project design tokens and native controls where practical. Do not add dependencies without approval.

## Reference observation

The video shows an icon rail that expands into a labeled sidebar with a search field, project list, and account area.
The implementation procedure below is a reusable interpretation, not a claim about the video's source code or timing.

## Procedure

1. Identify the navigation destinations and the current destination from application state.
2. Use a named button to expand or collapse the sidebar. Set its expanded state and associate it with the controlled region.
3. Keep destination links, order, accessible names, and focus stable in both modes. Retain visible focus and the current-page state.
4. Set compact and expanded sizes with project tokens. Use a bounded layout transition if motion is enabled; otherwise change the layout immediately.
5. On narrow screens, use an approved responsive alternative. Do not obscure focused content or force horizontal scrolling.
6. Keep the navigation operable during interruption and rapid toggles.

## Verification

Test expansion and collapse with pointer, keyboard, and touch; verify focus, current destination, narrow layout, rapid toggles, and reduced motion.
Record observed results through the approved project verification process. See [W3C reduced motion guidance](https://www.w3.org/WAI/WCAG22/Techniques/css/C39).

## Suggested CSS implementation

These values are starting points, not timings measured from the recording. Reuse existing project tokens if available; the fallback values shown keep this example independently usable. The examples are reference patterns, not a requirement to copy selectors or add dependencies. Prefer CSS transitions and keyframes for visual motion. Use application code only for state, data, geometry, or capabilities CSS cannot reliably provide. Do not use `transition: all`.

**Timing and defaults:** 240 ms, standard curve; compact 4rem, expanded 16rem.

**Integration:** Set data-expanded on the sidebar from the real toggle state; update aria-expanded on its button. The parent layout must permit the width change. Hide optional interactive content with normal state management, not opacity alone.

```css
.ui-sidebar {
  --ui-nav-compact: 4rem;
  --ui-nav-expanded: 16rem;
  inline-size: var(--ui-nav-compact);
  flex: none;
  transition: inline-size var(--ui-motion-layout, 240ms)
    var(--ui-ease-standard, cubic-bezier(.2, 0, 0, 1));
}
.ui-sidebar[data-expanded="true"] {
  inline-size: var(--ui-nav-expanded);
}
@media (prefers-reduced-motion: reduce) {
  .ui-sidebar { transition: none; }
}
```

Use a fixed-size rail or an overlay alternative when changing width would disrupt the main layout. No JavaScript animation loop is needed.

## CSS references

- [MDN: Using CSS transitions](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Transitions/Using)
- [MDN: cubic-bezier()](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/easing-function/cubic-bezier)
- [W3C: Reduced motion](https://www.w3.org/WAI/WCAG22/Techniques/css/C39)

## Optional contextual tooltip combination

When `ui-tooltip-contextual-reveal` is selected for this navigation component, show a label tooltip immediately beside each collapsed icon-only control on hover or keyboard focus. Place it outside the rail toward available space. Hide redundant label tooltips in expanded mode. Keep the accessible name available in both modes. Follow the selected tooltip skill for timing, placement, dismissal, and touch alternatives. Do not activate that skill automatically.

## Optional nested navigation combinations

When selected for this sidebar, `ui-navigation-nested-accordion` defines group disclosure and chevron movement; `ui-navigation-tree-connectors` defines decorative parent-child lines. Select each independently. Neither activates automatically. Keep group disclosure separate from actual destination selection, and preserve access to child destinations in collapsed mode.

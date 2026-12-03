# Transitions

**Goal:** when a page or a panel changes, the user sees what changed. The new content is ready at once.

## Coordinated transitions

Use one state attribute for all parts that change together, such as a panel that opens and its labels.
The tokens keep the parts in step. A JavaScript scheduler is not necessary.

```css
.panel {
    inline-size: 4rem;
    transition: inline-size var(--motion-layout) var(--ease-standard);
}
.panel[data-expanded="true"] { inline-size: 16rem; }

.panel__label {
    opacity: 0;
    transition: opacity var(--motion-fast) var(--ease-in);
}
.panel[data-expanded="true"] .panel__label {
    opacity: 1;
    transition: opacity var(--motion-enter) var(--ease-out);
}
```

1. Keep one source of state, such as `data-expanded`, set from the application state.
2. Use `--ease-in` and `--motion-fast` for parts that leave. Use `--ease-out` and `--motion-enter` for parts that arrive.
3. When the user changes the state again during a transition, CSS reverses it from the current position. Do not wait for the first transition to end.
4. Hide content that a user can operate with `hidden` or `inert`, not with `opacity` only.

## Page content

Keep the header and the navigation outside the animated region. Animate only the new content.

```css
.page-enter {
    animation: page-in var(--motion-enter) var(--ease-out) backwards;
}
.page-enter:focus-within { animation: none; }

@keyframes page-in {
    from { opacity: 0; translate: 0 var(--motion-travel); }
}
```

1. Show the new route, its data, and its focus target at once. The animation does not delay loading or focus.
2. Add the class only to content that the router mounted for the new route.
3. The router sets focus and scroll. The animation does not change them.

## View transitions

A same-document view transition can fade the old content out and the new content in. It is optional.

```js
function showRoute(update) {
    const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (!document.startViewTransition || reduce) {
        update();
        return;
    }
    document.startViewTransition(update);
}
```

```css
.route-content { view-transition-name: route-content; }
::view-transition-old(route-content) { animation-duration: var(--motion-fast); }
::view-transition-new(route-content) { animation-duration: var(--motion-enter); }
```

1. Check for `document.startViewTransition` before you use it. Without it, update at once.
2. Give the snapshot a name on the content region only. The header and navigation stay still.
3. Do not use a view transition and a CSS entrance for the same change.

## Tests

1. Go to a new page. Its content and focus target are ready before the animation ends.
2. Change pages five times in two seconds. Only the last page shows, with no mixed content.
3. Open and close a panel five times in two seconds. The final width and labels match the last action.
4. With reduced motion, each change is immediate.
5. In a browser without `startViewTransition`, the route still changes.

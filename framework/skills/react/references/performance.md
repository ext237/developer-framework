# React performance

1. Measure first. Use the React DevTools Profiler and the browser Performance panel with real data sizes.
2. Use the React Compiler when the project's build supports it. It adds memoization at build time.
3. Without the compiler, add `memo`, `useMemo`, or `useCallback` only where a measurement shows a slow render.
4. Do not compute large values during render on each update. Move the work to the server, a loader, or a memoized value.
5. Keep state close to where it changes. State high in the tree renders more components.
6. Split each route's code with `lazy()` or the framework's route splitting.
7. Do not load a large library on a page that does not use it.
8. Use list virtualization for long lists only after a measurement shows a problem. Test it with a keyboard and a screen reader.
9. Load images at the size they show. Follow the `web-testing` skill's `references/images.md`.
10. Do not send the same request twice from two components. Use the data cache.
11. Record the measurements before and after the change.

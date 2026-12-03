# SwiftUI performance

1. Measure first. Use the SwiftUI instrument in Instruments to find slow `body` updates and long view updates.
2. Keep `body` free of slow work. Do not sort, filter, format, or decode in `body`. Compute the value in the model.
3. Split a large view into small subviews. A subview updates only when its own inputs change.
4. Pass only the data a subview needs, not the whole model.
5. Use `LazyVStack`, `LazyVGrid`, or `List` for long collections.
6. Use stable `id` values. Do not use array indexes, or `UUID()` made in `body`, as identities.
7. Load images at the displayed size. Use thumbnails for lists.
8. Cancel old work: use `.task` and `.task(id:)`, not `onAppear` with an unstructured `Task`.
9. Profile scrolling, animation, launch time, and memory when a change affects them. Compare with the project baseline.

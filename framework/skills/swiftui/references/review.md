# SwiftUI review checks

Run these with the `swift` skill's review and security checks.

- Views contain no authorization, validation, or save logic.
- Each value has one source of truth. State is `private`. Models a view creates are in `@State`.
- List and navigation identities are stable.
- `body` does no slow work. Loading uses `.task`.
- Loading, empty, error, denied, and success states are shown.
- Controls are native and have accessibility labels. Text uses text styles.
- Color is not the only signal. Reduce Motion is respected.
- Previews use synthetic data.
- UI tests and the manual accessibility checks ran. The results are recorded.

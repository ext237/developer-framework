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
- Fields have visible labels, `textContentType`, and the right keyboard. Errors show next to the field, and input stays after a failure.
- A sheet with unsaved changes cannot close with a swipe, and asks before the changes are lost.
- Text that a person sees is in the string catalog. Numbers, money, and dates use `FormatStyle`. Layout uses leading and trailing.
- Touch targets are at least 44 by 44 points on iOS and iPadOS. Reduce Transparency is respected.
- UI tests and the manual accessibility checks ran. The results are recorded.

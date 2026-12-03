# SwiftUI coding style

The names here are examples. Use the project's recorded convention when it has one.

## Names

1. Name a view type for its purpose: `AccountSummaryView`, `DeleteConfirmationView`.
2. Use role names, not visual names: `primaryAction`, not `blueButton` or `leftPanel`.
3. Name actions for the operation: `saveChanges()`. Name Boolean state for the true condition: `isSaving`.
4. Keep SwiftUI's property-wrapper syntax and view-builder signatures.

## Files

1. Keep each view with the feature that owns its workflow: `Orders/OrderDetailView.swift`.
2. Name a view model `<Feature>Model.swift` or `<Feature>ViewModel.swift`, by the project's convention, and only when one is needed.
3. A small `private` subview can stay in the file of the view that uses it.
4. Move a control to `Shared/Components/` only after a second feature uses it.
5. Do not add `UI/`, `Views/`, and `Screens/` roots side by side.
6. Keep domain rules, data access, and permission checks out of view files.
7. Put named colors and images in the target's `Assets.xcassets`.

## Previews

1. Add a `#Preview` for each view, with the main states: loaded, empty, error, and denied.
2. Use synthetic data in previews. Never real accounts or secrets.
3. Add previews for dark mode and a large text size.

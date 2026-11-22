# SwiftUI Interface Standard

**Use when:** Work changes SwiftUI views for iOS, iPadOS, or macOS.

## Separate views from application behavior

1. Keep views responsible for presentation and user actions.
2. Keep authorization, record validation, and durable writes in approved services.
3. Treat view state as untrusted input to every protected operation.
4. Do not treat a hidden or disabled control as an access check.
5. Validate permission before sending protected data to a view.
6. Do not expose private fields in view models, debug descriptions, or previews.
7. Give each view one clear display responsibility.
8. Extract repeated patterns into shared components with typed inputs.
9. Keep the source of truth for editable state explicit.
10. Avoid multiple independent copies of the same mutable state.

## State, navigation, and interaction

1. Select state ownership from the supported SwiftUI data-flow APIs.
2. Do not create persistent model objects during each view evaluation.
3. Use stable identities for lists, updates, and navigation destinations.
4. Keep expensive calculations out of repeatedly evaluated view bodies.
5. Show loading, empty, error, denied, and success states explicitly.
6. Keep destructive actions separate from ordinary navigation controls.
7. Require confirmation for destructive actions when the product rule calls for it.
8. Preserve user input after validation errors and failed saves.
9. Make focus, keyboard shortcuts, and navigation behavior predictable.

## Accessibility

1. Use native controls before building custom gesture-only controls.
2. Give every interactive element a meaningful accessible label.
3. Provide an accessible value and state when visual content needs them.
4. Use Dynamic Type and support larger text without clipping controls.
5. Check VoiceOver reading order and meaningful actions on a real device.
6. Support keyboard interaction on iPadOS and macOS where applicable.
7. Do not use color, animation, or sound as the sole status cue.
8. Respect Reduce Motion, contrast settings, and other applicable user preferences.
9. Test focus and announcements after dynamic content changes.
10. Reject a UI flow that cannot meet applicable accessibility requirements.

## Rendering and performance

1. Measure slow view updates before adding caches or state wrappers.
2. Avoid expensive work during `body` evaluation.
3. Use lazy containers for large collections when appropriate.
4. Keep list identity stable to avoid unnecessary replacements.
5. Load images at a suitable size for their visible presentation.
6. Cancel outdated asynchronous work when a view no longer needs it.
7. Profile animation, scrolling, launch, and memory when affected.
8. Compare results with the approved performance baseline.

## Tests and review

1. Test view state with approved unit tests and service doubles.
2. Run UI automation for key navigation, input, error, and denial flows.
3. Test VoiceOver, large text, keyboard, and reduced motion manually.
4. Test permission revocation while a protected view is still visible.
5. Check that screenshots and UI diagnostics contain no protected values.
6. Record the tested platform, device or simulator, and commit.
7. Run the shared performance impact assessment on every view change.
8. Record SwiftUI structural checks as NOT VERIFIED until an approved analyzer executes.

## Official reference

[SwiftUI documentation](https://developer.apple.com/documentation/swiftui/)

## Identifier naming and code formatting

### Platform and toolchain rules

- Follow Swift naming and API rules for all view and model declarations.
- Preserve SwiftUI property-wrapper syntax, protocol requirements, and view-builder signatures.

### Project conventions

- Use `PascalCase` for view types and `lowerCamelCase` for properties, actions, and binding names.
- Name reusable views by their purpose, such as `AccountSummaryView` or `DeleteConfirmationView`.
- Name actions for the operation, such as `saveChanges`, and Boolean state for the true condition.
- Use role-based names rather than visual names such as `blueButton` or `leftPanel`.
- Use the owning Swift target indentation and formatter configuration.

### Verification

Run the native Swift formatter and required preview, accessibility, and compiler checks.

**Reference:** https://www.swift.org/documentation/api-design-guidelines/

## File names and file placement

### Platform and toolchain rules

- SwiftUI does not require a filename ending in `View.swift` or `ViewModel.swift`.
- Preserve actual Swift type, module, and Xcode target references when moving views.
- Use the app target's asset and localization settings for referenced resources.
- Follow the selected iOS or macOS target's native resource locations.

### Project conventions

- Keep each SwiftUI view with the feature that owns its user workflow.
- Name feature views `<Feature>View.swift`, such as `OrderDetailView.swift`.
- Name a view model `<Feature>ViewModel.swift` only when a view model is needed.
- Put reusable controls in one `Shared/Components/` owner after actual reuse.
- Keep domain rules, persistence, and permission checks outside presentation views.
- Keep view-specific previews next to source and tests in the native test target.
- Store named images and colors in the target's `Assets.xcassets`.
- Do not add duplicate `UI/`, `Views/`, and `Screens/` roots.

## Technology terms

| Term | Type | Meaning |
| --- | --- | --- |
| SwiftUI | Noun | A framework for declarative interfaces on Apple platforms. |

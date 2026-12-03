# State and data flow

Use the Observation framework (`@Observable`) for new code. It needs iOS 17, macOS 14, or later. For older targets, use `ObservableObject` with `@StateObject` and `@ObservedObject`.

| The value | Use | Example |
| --- | --- | --- |
| Belongs to this view only | `@State private var` | `@State private var isEditing = false` |
| Is a model that this view creates and owns | `@State private var` with an `@Observable` class | `@State private var model = OrderListModel()` |
| Is a model that a parent passes in, to read | A plain `let` or `var` property | `let order: Order` |
| Is a model that a parent passes in, to edit with bindings | `@Bindable` | `@Bindable var draft: OrderDraft` |
| Is a value that a parent owns, to edit | `@Binding` | `@Binding var quantity: Int` |
| Is shared through the view tree | `@Environment` | `@Environment(Session.self) private var session` |
| Is a small user setting | `@AppStorage` | Not for secrets or personal data |

## Rules

1. Mark state `private`. A parent passes data in, not state.
2. Do not create a model in a view property without `@State`. SwiftUI can create the view many times.
3. Do not copy the same value into two `@State` properties. Derive one from the other.
4. Mark `@Observable` model classes `@MainActor` when views read them.
5. Add a view model only when the view has logic to test, such as loading, validation, or state changes. A simple view uses its data directly.
6. Edit a copy (a draft) of a record. Save the draft through the service. Keep the draft after a failed save.
7. Treat values from a view as untrusted input to the service.
8. Use `.task(id:)` to reload when a value changes. SwiftUI cancels the old task.
9. Keep secrets out of `@AppStorage` and `@SceneStorage`. Use the Keychain.

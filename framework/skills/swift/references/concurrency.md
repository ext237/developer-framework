# Swift concurrency

These rules use Swift 6 strict concurrency checking. The compiler finds data races. Fix the errors, do not hide them.

## Isolation

1. Put UI state and UI types on `@MainActor`.
2. Put shared mutable state that is not UI state in an `actor`.
3. Make value types `Sendable`. Most structs and enums with `Sendable` members get it automatically.
4. Make a class `Sendable` only if it is `final` with `let` properties of `Sendable` types.
5. Use `@unchecked Sendable` or `nonisolated(unsafe)` only with a lock and a comment that explains why the type is safe.
6. In Swift 6.2 and later, a project can make `@MainActor` the default for an app target. Record the choice in the project.
7. Mark a function `@concurrent` when it must run off the main actor in a project with that default.

## Tasks

1. Use `async let` and `withTaskGroup` for parallel work. The child tasks end with their parent.
2. Each unstructured `Task { }` has an owner. Store it and cancel it when the owner goes away.
3. Do not use `Task.detached` unless the work must not inherit the actor or priority. Write the reason.
4. Check `Task.isCancelled` or call `try Task.checkCancellation()` in long work.
5. Pass cancellation through to network and file calls.

## Actor reentrancy

1. State in an actor can change at each `await`. Check the state again after an `await`.
2. Do not hold an assumption about actor state across an `await`.

## Retries

1. Make each retried write safe to repeat. See the `http-api` skill.
2. Wait a growing, random time between retries. Stop after a set number of tries.

## Older code

1. Use `withCheckedContinuation` or `withCheckedThrowingContinuation` to wrap a completion handler. Resume each continuation exactly once.
2. Replace `DispatchQueue` locks with actors in new code.
3. Do not mix a `DispatchSemaphore` wait with `async` code. It can deadlock.

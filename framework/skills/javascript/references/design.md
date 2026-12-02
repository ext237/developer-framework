# Design and errors

**Goal:** code that a reader can follow, test, and change without fear of side effects.

## Modules

1. Give each module one topic. Export only what other modules use.
2. Do not use global variables. Pass values, or import them.
3. Keep calculations and state changes separate from network, DOM, and storage effects. A test can call a pure function without a browser or a server.
4. Do not run side effects when a module is imported, except in the entry file.
5. Keep event handlers short. Call a named function that does the work.

## Function boundaries

1. Use positional parameters for one or two related values.
2. Use an options object for three or more values, or for values that are optional.
3. Do not hide two different actions behind a Boolean parameter. Write two functions.
4. Give units in names: `timeoutMs`, `amountCents`, `widthPx`.

## Errors

1. Throw `Error` objects or subclasses, never strings.
2. Return a result value, such as `{ ok: false, reason: "not_found" }`, for an expected failure that the caller must handle.
3. Do not catch an error and ignore it. Handle it, or let it go to the caller.
4. Show the user a short message. Log the details where the developer can see them, without private data.
5. Check `response.ok` after each `fetch()`. A 404 or 500 response does not throw.

## Async code

1. Use `async` and `await`. Do not mix them with `.then()` chains in one function.
2. Await or return each promise. A promise that nobody handles hides errors.
3. Run independent requests together with `Promise.all()` or `Promise.allSettled()`.
4. Pass an `AbortSignal` to long tasks so the caller can cancel them.

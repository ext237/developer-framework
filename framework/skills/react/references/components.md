# Components, state, and data

## Components

1. Give each component one job that you can name. Split a component when it has two.
2. Type the props with TypeScript, or document them with JSDoc.
3. Keep data loading apart from display. A display component takes data in props, so a test can give it any data.
4. Pass a callback prop for each action, such as `onSave`. Do not let a child change the parent's data directly.
5. Make a shared component only after the second real use. Put it with its first owner until then.
6. Do not define a component inside another component. It loses its state on each render.

## State

| Data | Where it lives |
| --- | --- |
| Data from the server | The project's data cache, such as TanStack Query, or the framework's loader |
| Text in a form field | The form, or the field component |
| The open or closed state of one panel | The component that shows the panel |
| A value that many distant components need, such as the theme | Context |
| A value in the URL, such as a filter or a page number | The URL. It survives a reload and can be shared. |

1. Keep one source of truth for each value. Do not copy props into state, unless the prop is only a starting value.
2. Compute a value from other state during render. Use `useMemo` only when a measurement shows it is slow.
3. Use `useReducer` when several values change together.
4. Reset a component's state by changing its `key`, not with an effect.

## Effects

Use an effect only to sync with a system outside React: a subscription, a timer, a browser API, or a third-party widget.

1. List each value the effect reads in its dependencies. Do not turn off the dependency lint rule.
2. Return a cleanup function that undoes the effect.
3. Handle events in the event handler, not in an effect that watches state.
4. In development, React runs each effect twice. The effect must work after a cleanup and a second run.

## Data loading

1. Use the project's data cache or the framework's loader. Do not fetch in an effect unless the project has neither.
2. When you fetch in an effect, ignore or abort a response that a newer request replaced. Use `AbortController`.
3. Key cached data by the user and the query. Clear it at logout.
4. After a change on the server, update or refresh each cached query that shows the changed data.
5. Use an optimistic update only when a failure puts the screen back to the true state, and tells the user.

## Forms

1. Name each submit button for its action, such as "Save invoice".
2. Keep the user's values after a validation error or a failed save.
3. Show each server error beside its field. Follow the `ui-design` skill's `references/forms.md`.
4. Disable a second submit while the first is in progress. Use `useActionState` or `useFormStatus` in React 19.
5. Warn before the user leaves a page with unsaved changes.
6. Client validation helps the user. The server validates again.

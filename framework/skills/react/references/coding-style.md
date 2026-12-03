# React coding style

The `javascript` skill's formatting rules apply. The names and folders here are examples. Use the project's recorded convention when it has one.

## Names

| Element | Form | Example |
| --- | --- | --- |
| Component and its file | `PascalCase` | `OrderSummary.tsx` |
| Hook and its file | `useCamelCase` | `useOrderStatus.ts` |
| Event handler | `handle` + event | `handleSaveClick`, `handleSubmit` |
| Callback prop | `on` + action | `onSave`, `onClose` |
| Boolean prop | The true state | `isExpanded`, `canDelete` |
| Test file | Beside the component | `OrderSummary.test.tsx` |

## Layout for a single-page app

```text
src/
    features/<feature>/  Components, hooks, and state for one feature
    components/          Shared components, after the second real use
    assets/              Imported images and fonts
public/                  Files served as they are, such as favicon.ico
```

1. Group code by feature, not by kind of file.
2. Keep one test placement for the project: beside the file, or in `tests/`.
3. A framework, such as Next.js, sets route file names, such as `page.tsx` and `layout.tsx`. Keep them. Check the URLs and the build before you move a route file.
4. Keep build output out of `src/` and out of Git.
5. Do not rename a component or a hook only to match a new preference.

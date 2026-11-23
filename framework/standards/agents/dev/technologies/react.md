# React User Interface Standard

**Use when:** The project uses React to render a user interface.

**Depends on:** `javascript.md` or `typescript.md`, according to the project language, `../../../shared/accessibility.md`, and approved project UI requirements.

## Component structure

1. Give each component a name that describes its visible responsibility.
2. Document prop contracts and explicit state ownership. Use typed props when the project uses TypeScript.
3. Keep data access separate from the component's display logic when practical.
4. Use shared components for repeated controls and interaction patterns.
5. Do not create a second dialog, notification, or theme system without approval.
6. Keep browser DOM changes declarative through React when possible.
7. Use stable keys for repeated items. Do not use unstable keys that lose input state.
8. Avoid hidden effects in render functions. Keep render output deterministic.
9. Document public component behavior and non-obvious keyboard interactions.

## State, effects, and network work

1. Keep state close to the components that own it.
2. Use derived values instead of copying the same value into multiple state variables.
3. Use effects only for work that must synchronize with an external system.
4. Include correct effect dependencies. Do not suppress dependency warnings without review.
5. Cancel or ignore stale network responses when a newer request replaces them.
6. Do not clear unsaved form values after an unrelated UI update.
7. Show loading, empty, error, conflict, and denied states separately.
8. Do not claim a save succeeded before the server confirms it.
9. Use optimistic updates only when failure recovery restores a correct view.

## Accessible interaction

1. Use a native HTML control when it meets the required behavior.
2. Give each control a clear accessible name and a specific visible label.
3. Keep keyboard operation and focus order consistent with visual order.
4. Show a visible focus indicator against each supported background.
5. Associate errors with the affected field and provide a useful correction.
6. Restore focus after a modal closes. Do not trap focus in a nonmodal panel.
7. Announce important asynchronous status changes without repeated announcements.
8. Use text or accessible labels with color indicators.
9. Respect reduced motion and the supported zoom and reflow requirements.
10. Apply WCAG 2.2 AA and any stricter approved project rules.
11. Do not expose forbidden fields in DOM text, attributes, labels, or accessibility metadata.

## Forms and destructive actions

1. State the action on each button, such as `Save invoice` or `Delete draft`.
2. Show which fields are required before submission.
3. Keep the user's values after a validation failure.
4. Confirm irreversible actions when the approved workflow requires confirmation.
5. Protect unsaved data during navigation or concurrent edits.
6. Handle expired sessions and denied saves without showing protected information.
7. Do not rely on client validation to authorize a request.

## Performance

1. Measure an actual rendering problem before adding memoization.
2. Avoid repeated large computations during render.
3. Use list virtualization only after confirming it preserves accessibility.
4. Split expensive route assets when an approved performance goal requires it.
5. Test loading, navigation, and interaction timing with representative data.
6. Do not ship optional feature assets on unrelated pages without need.

## Tests and review

1. Test component behavior through its visible outputs and accessible roles.
2. Test keyboard actions and focus changes with realistic user events.
3. Test loading, errors, permission denial, stale state, and save conflicts.
4. Run axe-based checks for automated accessibility findings.
5. Run real browser tests for important flows with the approved browser tools.
6. Record the manual keyboard and screen-reader result when required.
7. Test responsive layouts, text zoom, contrast, and reduced-motion preferences.
8. Do not report full accessibility compliance from an automated scan alone.
9. Record the exact tested commit and affected QA case IDs.

## Review questions

- Can a keyboard user complete the same authorized workflow?
- Does the component display errors without losing the user's input?
- Does every protected action still require server authorization?
- Does the UI follow the single approved design system?

## Semantic HTML and shared styles

1. Read `html.md` for semantic content and accessible form structure.
2. Read `css.md` for shared layout, tokens, spacing, and mobile controls.
3. Use native form labels and error associations before custom ARIA.
4. Keep presentation and client interaction separate from server business logic.
5. Do not use hidden controls or disabled buttons as authorization checks.
6. Treat server data as untrusted and display only authorized response fields.
7. Require server authorization before any protected form submission takes effect.
8. Flag security-sensitive rendered HTML for full security review.
9. Reject markup that cannot pass applicable WCAG requirements.
10. Test input tampering and response disclosure through the real API.

## Component performance review

1. Profile repeated renders and expensive derived values before adding memoization.
2. Avoid unnecessary effects and duplicated fetches in component lifecycles.
3. Defer large route assets when loading measurements justify the split.
4. Measure list rendering and interaction cost with representative data sizes.
5. Consider list virtualization when measured rendering costs require it.
6. Test loading, interaction, layout stability, and accessibility together.
7. Record the result in the required performance impact assessment.

## Route transitions, dialogs, and cache review

1. Use client-side route changes where they improve the approved user flow.
2. Preserve direct links, history, and keyboard navigation across route changes.
3. Prefer a focused dialog for a short action that should preserve page state.
4. Use a full route for long forms, complex content, or direct-link requirements.
5. Manage dialog focus, close behavior, and announcements with accessible controls.
6. Keep server authorization on every read, save, export, and background refresh.
7. Use the approved data cache. Do not add a second cache without review.
8. Scope cached protected data to the current actor and record permissions.
9. Invalidate related cache entries after a confirmed mutation.
10. Cancel stale queries and prevent repeated requests across component lifecycles.
11. Clear protected cached state on logout and access revocation.
12. Measure interaction delay, route bytes, request counts, and memory usage.

## Source structure check

Run `python3 standards/shared/tools/check_code_structure.py <changed-source-paths>` after code changes.
Use the matching language analyzer and record the result.
A missing parser or manual check is NOT VERIFIED, not PASS.
Refactor oversized functions or components before accepting the change.

## Identifier naming and code formatting

### Platform and toolchain rules

- Start a React component name with an uppercase letter so JSX can distinguish it from an HTML element.
- Prefix custom Hook functions with `use` and obey the Rules of Hooks.
- Preserve the reserved exports, route names, and file suffixes of the selected React framework.

### Project conventions

- Use `PascalCase` for components, `useCamelCase` for custom Hooks, and `camelCase` for callbacks and props.
- Name event handlers by action and trigger, such as `handleSaveClick` or `handleSubmit`.
- Name callback props after actions, such as `onSave` or `onClose`.
- Name Boolean props for their true state, such as `isExpanded` or `canDelete`.
- Commit the approved frontend formatter configuration before writing components.
- Follow the JavaScript or TypeScript guide for shared formatter values when it applies.
- Do not rename a component or Hook only to satisfy a new session preference.

### Verification

Run the approved React Hooks ESLint rules and the project formatter in check mode.

**Reference:** https://react.dev/reference/rules/rules-of-hooks

## File names and file placement

### Platform and toolchain rules

- React itself does not require particular folder names or component filenames.
- Preserve reserved filenames and paths required by the selected router or build tool.
- For Next.js App Router, keep route entry files named `page` and `layout` with approved extensions.
- For Next.js Pages Router, follow the active `pages/` routes and their filenames.
- Do not rename route files without checking URLs, imports, and build results.

### Project conventions

- For standalone React applications, put application code in `src/`.
- Keep feature-owned components and state in `src/features/<feature>/`.
- Put reused components in `src/components/` only after real cross-feature use.
- Name component files in PascalCase, such as `OrderSummary.tsx` or `OrderSummary.jsx`.
- Name hooks with `use`, such as `useOrderStatus.ts`.
- Place tests beside the owner, such as `OrderSummary.test.tsx`, or in `tests/`.
- Use one test-placement strategy throughout a feature.
- Keep component-specific styles with the component or in the approved style owner.
- Keep URL-served assets in `public/assets/` and imported assets in `src/assets/`.
- Do not add a competing `pages/` tree when the router already owns routes.
- Keep generated build files out of the authored `src/` tree.

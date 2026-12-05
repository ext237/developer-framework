---
name: react
description: React standards for components, state, effects, data loading, forms, accessibility, security, performance, and testing, including WordPress block editor components and server components in a React framework. Use when writing, changing, reviewing, or testing React components or hooks in .jsx or .tsx files.
license: MIT
metadata:
  author: "Joe Lippeatt"
  copyright: "Copyright (c) 2026 Joe Lippeatt"
  source: "https://github.com/ext237/developer-framework"
  notice: "Keep the license and copyright notice in each copy of this skill."
---

# React

Use this skill together with the `javascript` skill. It holds the language rules: security, design, TypeScript, formatting, and testing.
The `html` and `css` skills apply to the markup and styles that components render. The `ui-design` and `ui-components` skills apply to the design.
This skill adds only the React rules, and the changes listed in [What these rules replace](#what-these-rules-replace).

## First, identify the setup

| Setup | Also read |
| --- | --- |
| A single-page app, built with Vite | Only this skill |
| A React framework with server components, such as Next.js or React Router | [references/server.md](references/server.md) |
| A WordPress block or a block editor panel | The `wordpress` skill's `references/frontend.md`. Import React from `@wordpress/element`. |

## Always apply

1. Name each component for what it shows, in `PascalCase`. Start each hook name with `use`.
2. Follow the Rules of Hooks. Call hooks at the top level of a component or hook only.
3. Keep render pure. Do not change data, call the network, or read the clock during render.
4. Keep state in the lowest component that needs it. Compute derived values during render. Do not copy them into state.
5. Use an effect only to sync with something outside React. Do not use an effect to compute a value or to respond to an event.
6. Give each item in a list a stable key from the data. Do not use the array index for a list that can change order.
7. Use a native HTML element when it does the job: `<button>`, `<a href>`, `<input>`, `<dialog>`.
8. Never pass untrusted HTML to `dangerouslySetInnerHTML`.
9. Show loading, empty, error, denied, and conflict states. Do not show success before the server confirms it.
10. Keep authorization on the server. A hidden component is not a permission check.
11. Use the project's one design system, one dialog, one toast, and one data cache. Do not add a second one.
12. Run ESLint with the React Hooks rules, the formatter, and the type check before you hand in a change.

## What these rules replace

| `javascript` skill rule | React rule | Reason |
| --- | --- | --- |
| `camelCase` file names | `PascalCase.tsx` for component files, `useName.ts` for hooks | JSX tells components from HTML elements by the capital letter |
| Insert text with `textContent` | Render text in JSX. React escapes it. | React owns the DOM |
| Change the DOM with DOM methods | Change state. Use a ref only for focus, measuring, and third-party widgets. | React owns the DOM |

## Read more only when needed

| When the task involves | Read |
| --- | --- |
| Component structure, props, state, effects, data loading, forms | [references/components.md](references/components.md) |
| Focus, dialogs, live regions, keyboard, route changes | [references/accessibility.md](references/accessibility.md) |
| Server components, server functions, server rendering | [references/server.md](references/server.md) |
| HTML injection, URLs, secrets, data in the client | [references/security.md](references/security.md) |
| Slow renders, memoization, the React Compiler, large lists, code splitting | [references/performance.md](references/performance.md) |
| Names, file layout, imports | [references/coding-style.md](references/coding-style.md) |
| Writing or running tests | [references/testing.md](references/testing.md) |
| Reviewing a React change | [references/review.md](references/review.md) and [references/security.md](references/security.md) |

## Tools

- [tools.json](tools.json): the React Hooks ESLint plugin, the JSX accessibility plugin, and React Testing Library. The `javascript` skill lists Node.js, ESLint, Prettier, TypeScript, and Vitest.

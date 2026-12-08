# Server components and server functions

Read this file when the project uses a React framework with server components, such as Next.js App Router or React Router in framework mode.

Next.js 16.2 and later has its documents in `node_modules/next/dist/docs/`. They match the installed version. Read them before the APIs that you remember.

## Boundaries

1. Components are server components by default. Add `"use client"` only at the top of a file that needs state, effects, or browser APIs.
2. Keep the client part small. Pass server data to it as props.
3. Mark modules that must never reach the browser with `import "server-only"`. Keep secrets and database code in them.
4. Pass only the fields the client needs. Each prop of a client component is sent to the browser.

## Server functions

A function marked `"use server"` is a public HTTP endpoint. Anyone can call it with any arguments.

1. Check authentication and authorization inside each server function. Do not trust the page that called it.
2. Validate each argument at runtime with a schema.
3. Return a typed result with field errors. Do not throw an error message that shows internal details.
4. Refresh or revalidate each cached page that shows the changed data.

## Caching and rendering

1. Know which pages the framework caches. A cached page must not contain one user's private data.
2. Scope each cache key to the user when the data is private.
3. Do not read cookies or headers in a component that the framework caches for all users.
4. Show a loading state with `<Suspense>` for slow data. Keep the rest of the page usable.

## Tests

1. Call each server function directly in a test with a denied user and with invalid arguments.
2. Check the HTML that the server sends. It contains no secret and no other user's data.

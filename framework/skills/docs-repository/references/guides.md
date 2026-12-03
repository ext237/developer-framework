# User guide and API guide

## User guide

**Goal:** a user completes each task without help, and recovers when something goes wrong.

Put the guide in `docs/user-guide/README.md`. Split it into one file for each task when it grows long.

1. Start with access: how to get an account, the permissions, and the first sign-in.
2. Write one section for each user task, not for each screen.
3. Give the steps in order, and the result that the user sees.
4. Give the errors that a user can see, what they mean, and what to do.
5. State the limits: file sizes, numbers of items, and supported browsers or devices.
6. Use the names that the interface shows, with the same spelling and case.
7. Give each section the feature ID that it documents, such as `JAMES-001`. Then a writer can find the section when the feature changes.
8. Update the guide in the same change as the feature. A feature is not done until its user guide is correct.
9. Use screenshots only when text is not enough. Give each one alternative text. Do not show real user data.

| Headings |
| --- |
| Getting started, Tasks |

## API guide

**Goal:** a developer connects to the API and handles its errors with no help.

1. Add `docs/api/README.md` when the project provides or uses an API.
2. Use the `http-api` skill's `assets/api-guide-template.md` for an HTTP API.
3. Link to the OpenAPI file. Do not copy the operations into the guide.
4. Link the guide from the README.
5. For an API that the project uses, record the provider, the API version, the setting names, and the limits. Say what the project does when the API fails.
6. Never put a real key, token, or private address in the guide.

| Headings |
| --- |
| The headings of the API guide template |

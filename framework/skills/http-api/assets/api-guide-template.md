# <API name> guide

Use this outline for an API that the project provides or calls. Remove the sections that do not apply.

## Versions and compatibility

- Application version:
- Provided contract versions, with a link to each OpenAPI file:
- Called provider APIs and their pinned versions:
- Support and deprecation policy:

## Setup and authentication

- Base URL for each environment:
- Configuration keys. Do not write secret values here.
- Authentication method, and how to get credentials:
- Permissions or scopes for each operation:
- A safe example request and response, with synthetic data:

## Operations and integration

- Operations, with their inputs and outputs. Link the OpenAPI file for the full list.
- Pagination, filters, and sort order:
- Rate limits and the `Retry-After` behavior:
- Error types, and what a client does for each:
- Idempotency keys and repeated requests:
- For a called API: what the project uses it for, and the provider limits.
- For a called API: what happens when the provider is down.

## Migration and support

- Changes in this version, and changes that break clients:
- Deprecated fields and endpoints, with sunset dates and replacements:
- Support contact:
- Links to release notes and contract test results:

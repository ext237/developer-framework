# Review checks

Use these checks when a change adds or changes code that calls the Lightroom cloud API. Also use the checks in [security.md](security.md).

- Each call sends `X-API-Key` and `Authorization: Bearer`.
- Each JSON response has the `while(1){}` prefix removed before the parse, with a pattern that permits spaces.
- The code uses the `base` URL and the `links` from the responses when they are available.
- The code uses only documented APIs.
- `5xx` and `429` responses are retried with exponential backoff, no more than 3 times. Other errors are retried only as [workflows.md](workflows.md) says.
- An upload checks the entitlement, the storage, and the catalog first. Each upload error in [workflows.md](workflows.md) has its action.
- New assets have `importedOnDevice` set to the API key. Project albums have `serviceId` set to the API key.
- The code gets the smallest rendition that the screen needs, and caches resources for the session.
- The user interface says "Adobe Photoshop Lightroom" first, and does not call the Lightroom storage "Creative Cloud".
- The change was tested with a test Adobe account.

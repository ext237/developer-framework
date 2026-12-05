# Workflows

**Goal:** each upload and each read works the first time, and each error has a clear result for the user.

The API reference is at https://developer.adobe.com/lightroom/lightroom-api-docs/api/. Read the reference for each call that you add.

## Before an upload

1. Get the account: `GET /v2/account`.
2. Check that `entitlement.status` is `subscriber` or `trial`. Other values get `403` on each call. Tell the user that a Lightroom plan is necessary.
3. Check the storage: `entitlement.storage.limit` minus `entitlement.storage.used` must be larger than the total size of the files.
4. Get the catalog: `GET /v2/catalog`. Keep the `catalog_id` for the next calls. A `403` means that the user has no catalog. Tell the user to sign in to a Lightroom app first.

## Upload a photo or a video

1. Make a new GUID with no hyphens for the `asset_id`.
2. Create the asset: `PUT /v2/catalogs/{catalog_id}/assets/{asset_id}`. Set `importedOnDevice` to the app's API key.
3. Upload the file: `PUT /v2/catalogs/{catalog_id}/assets/{asset_id}/master`. Set the correct `Content-Type`.
4. For a file larger than 200 MB, upload parts with `Content-Range` headers.

## Upload errors

| Response | Meaning | Action |
| --- | --- | --- |
| `412` | The file is already in the catalog. | Skip the file. |
| `413` | The user's storage is full. | Tell the user. Stop each upload. |
| `415` | The content type is not the file type. | Correct the `Content-Type`, and try again one time. |
| `400` | The JSON is not correct. | Correct the JSON. Do not retry the same request. |
| `404` on asset create | The `catalog_id` changed. | Get the catalog again, and use the new `catalog_id`. |

## Errors for each call

| Response | Meaning | Action |
| --- | --- | --- |
| `401` | No access token | Send the access token. |
| `403` with `error_code` `4300` | The access token expired. | Get a new access token, then try again. |
| `403` with code `403003` | The API key is wrong or not subscribed. | Stop. Tell the owner. |
| `429` | Too many requests. The body is empty. | Wait with exponential backoff. Retry no more than 3 times. |
| `5xx` | Service error | Wait with exponential backoff. Retry no more than 3 times. Check https://status.adobe.com/. |

## Renditions

1. Each photo has JPEG renditions: `thumbnail2x` (320 pixels), `640`, `1280`, and `2048`. Use the smallest one that the screen needs.
2. Renditions change when the user edits the photo. Do not keep a cached rendition for a long time.
3. The `fullsize` and `2560` renditions are for print. They need Adobe's approval for the integration.
4. For a print rendition, request it, then check with `HEAD` until it is available. Wait with exponential backoff, for no more than 10 minutes. Adobe deletes the rendition after 1 day.
5. A photo with generative AI edits needs Content Credentials (C2PA) outside Adobe. Only the `fullsize` rendition has them.

## Project albums

1. Put the app's uploads in a project album, so that the user finds them in the Lightroom "Connections" panel.
2. Make a new GUID with no hyphens for the `album_id`. Create the album: `PUT /v2/catalogs/{catalog_id}/albums/{album_id}`.
3. Set `serviceId` to the app's API key, and `publishInfo.version` to 3.
4. Add no more than 50 assets in each call.
5. Find the app's albums with `GET /v2/catalogs/{catalog_id}/albums?subtype=project`.

## Lists and pages

1. Use the `next` link in a response to get the next page.
2. Get only the pages that the user will probably see next. Get no more than 2 pages ahead.

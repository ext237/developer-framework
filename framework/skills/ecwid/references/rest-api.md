# REST API, tokens, and webhooks

Read this file before an app, a script, or an agent reads or changes Ecwid store data.

## Tokens and scopes

1. Each request needs the store ID and an access token. Requests go to `https://app.ecwid.com/api/v3/<store ID>/`, with the header `Authorization: Bearer <token>`.
2. A secret token can read and change store data within its scopes. Use it only on a server. Never put it in the storefront, the browser, or Git.
3. A public token reads only public data, such as enabled products. It is safe in the storefront.
4. Tokens do not expire. When a token leaks, remove the app, and make a new one.
5. For one store, make a custom app in the store's admin, and copy its tokens. No OAuth is necessary.
6. Make a separate custom app for agent work, with read-only scopes, such as `read_catalog` and `read_orders`. Add a write scope only for a task that the owner approved.

## Limits

1. The API accepts up to 600 requests each minute for each token.
2. Read lists in pages. Do not read the full catalog or all orders in a loop with no limit.
3. On status 429, wait, and try again with a longer wait each time.

## Change data

1. Read the current values, and save them to a file before the change.
2. Show the owner the list of changes: each product, field, old value, and new value.
3. Change only after approval. Change a small group first, and check it in the storefront.
4. Keep the saved file, so that the old values can come back.

## Webhooks

1. When a delivery fails, Ecwid sends the webhook again. It tries every 15 minutes for 4 tries, then each hour, for up to 24 hours. Make the handler safe for the same event two or more times.
2. Check the webhook signature as the Ecwid documents describe, before the handler uses the event.
3. Answer the webhook first. Do the slow work after the answer.

## Third-party connectors

Some services, such as Zapier, Truto, and viaSocket, connect Ecwid to AI tools. They keep the store's token on their servers. Use one only after the `dependencies` skill's report and the owner's approval. A custom app with read-only scopes and direct REST calls keeps the token with the owner.

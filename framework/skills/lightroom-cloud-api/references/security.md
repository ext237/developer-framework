# Security

**Goal:** the user's Adobe account, tokens, and photos stay safe.

## Secrets and tokens

1. Keep the client secret on the server, in the project's secret store. Never put it in a mobile app, a desktop app, or browser code.
2. Encrypt each stored access token and refresh token at rest.
3. Never write a token, the client secret, or a full request with headers to a log.
4. Use the OAuth `state` value, and check it on the return. Exchange the code for tokens on the project's server, with the client secret.
5. Add PKCE only after the owner confirms in the Adobe Developer Console that the Lightroom Services credential supports it. Adobe documents only the flow with a client secret.
6. Register only the exact return URLs in the Adobe Developer Console.
7. Delete the user's tokens when the user disconnects the app or deletes the account.

## User data

1. Ask the user before each new kind of access, such as uploads or reading the library.
2. Read only the photos and the metadata that the feature needs.
3. Keep copies of photos and renditions only for as long as the feature needs them. Delete them after that.
4. Tell the user in the privacy policy which Lightroom data the app reads, stores, and sends, and why.
5. Do not remove Content Credentials (C2PA) from a photo with generative AI edits.

## Security review checks

- No client secret, access token, or refresh token in the code, in Git, in browser code, or in a log.
- Stored tokens are encrypted at rest, and are deleted when the user disconnects the app.
- The OAuth flow checks `state`, uses exact return URLs, and exchanges the code on the server.
- The app reads only the data that the feature needs, and deletes cached copies when they are not needed.
- The app gets the user's consent before each upload.

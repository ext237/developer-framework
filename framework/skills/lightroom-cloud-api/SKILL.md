---
name: lightroom-cloud-api
description: Rules to use the Adobe Lightroom cloud API (Lightroom Services, lr.adobe.io) from an app or a web service - the partner integration, OAuth with Adobe IMS, tokens, the while(1){} response prefix, uploads, renditions, project albums, retries, caching, and Adobe branding. Use when a task calls, changes, reviews, or tests code that uses the Lightroom cloud API. Not for Lightroom Classic plug-ins.
license: MIT
metadata:
  author: "Joe Lippeatt"
  copyright: "Copyright (c) 2026 Joe Lippeatt"
  source: "https://github.com/ext237/developer-framework"
  notice: "Keep the license and copyright notice in each copy of this skill."
---

# Lightroom cloud API

**Goal:** the app uses the user's Lightroom cloud library only with the user's permission. It protects the tokens, and follows Adobe's partner rules.

The Lightroom cloud API is a REST API at `https://lr.adobe.io`. It works with the photos that the cloud Lightroom apps store. For Lightroom Classic plug-ins, use the `lightroom-classic-plugins` skill.
Use this skill with the `http-api` skill when the project has its own API, and with the project's language skill.

## Always apply

1. The owner registers the integration in the Adobe Developer Console, with "Lightroom Services". The integration gives the API key and the client secret.
2. Never put the client secret or a token in the code, in Git, or in a log. Keep the client secret on the server. A mobile, desktop, or browser app signs in through the project's server.
3. Sign in each user with OAuth 2.0 through Adobe IMS. Request the scopes `openid`, `AdobeID`, `lr_partner_apis`, and `lr_partner_rendition_apis`.
4. Encrypt each stored access token and refresh token. Delete the tokens when the user disconnects the app.
5. Send the API key in the `X-API-Key` header and the access token in the `Authorization: Bearer` header on each call.
6. Remove the `while(1){}` prefix from each JSON response before you parse it. The prefix can have spaces, such as `while (1) {}`. Use Adobe's pattern: `^while\s*\(\s*1\s*\)\s*{\s*}\s*`.
7. Use the `base` URL and the `links` in each response for the next request. Do not build URLs yourself when a link is available.
8. Use only the documented APIs. Adobe can stop an undocumented API with no warning.
9. Retry a `5xx` or `429` response with exponential backoff, no more than 3 times. Retry other errors only as [references/workflows.md](references/workflows.md) says.
10. Cache each resource for the session. Get the smallest rendition that the screen needs. Do not get resources that the user will probably not see.
11. Get the user's consent before you upload a photo to the user's library. Upload only the file types that Lightroom supports.
12. Write "Adobe Photoshop Lightroom" in the first and most visible place, then "Lightroom". Do not call the Lightroom storage "Creative Cloud".
13. Ask the owner before you request extra access from Adobe, such as refresh token renewal or print renditions.
14. Test with a test Adobe account. Never test with the owner's real Lightroom library.

## Run on changed files before you hand back

| Changed file | Check |
| --- | --- |
| Code that calls the API | The project's language checks and tests, with the API replaced by a test double |
| The integration or the sign-in | `curl -H "X-API-Key: $LR_API_KEY" https://lr.adobe.io/v2/health`, with the test API key in the `LR_API_KEY` environment variable |
| An upload or a rendition flow | Do the flow with the test Adobe account |

Report PASS, FAIL, or NOT RUN with a reason.

## Read more only when needed

| When the task involves | Read |
| --- | --- |
| Account checks, uploads, renditions, project albums, errors | [references/workflows.md](references/workflows.md) |
| Tokens, secrets, consent, user data | [references/security.md](references/security.md) |
| Review an API change | [references/review.md](references/review.md) and [references/security.md](references/security.md) |

# React security

The `javascript` skill's `references/security.md` applies. This file adds the React rules.

1. Render text in JSX. React escapes it.
2. Do not use `dangerouslySetInnerHTML` with data from users or other systems. When the content must be HTML, clean it with DOMPurify on the client and on the server.
3. Check each URL from data before you put it in `href` or `src`. Allow only `https:`, `http:`, `mailto:`, or relative URLs. React does not block every `javascript:` URL.
4. Do not spread untrusted objects into props: `<a {...data}>`. An attacker can set `href` or `on*` props.
5. Do not put secrets in client code or environment variables that the bundler exposes, such as `VITE_*` or `NEXT_PUBLIC_*`.
6. Do not store tokens in `localStorage`. Use secure, `HttpOnly` cookies that the server sets.
7. Treat each prop from the server as visible to the user. Filter protected fields on the server.
8. A hidden button or route is not authorization. The server checks each request.
9. In a server component framework, follow [server.md](server.md): server functions are public endpoints.

## Security review checks

- No untrusted value reaches `dangerouslySetInnerHTML`, or it is cleaned with DOMPurify.
- URLs from data are checked before `href` and `src`.
- No untrusted object is spread into props.
- No secret is in client code, public environment variables, or the bundle.
- Each server function checks the user and validates its arguments.
- Props and cached pages contain only data that the current user has permission to see.

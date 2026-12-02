# CSS security

CSS cannot protect data. The server must check each permission. These rules stop CSS from leaking data or loading untrusted code.

1. Do not hide private data with `display: none` or `visibility: hidden`. The data is still in the page.
2. Do not put a secret or private data in CSS, class names, or `content:` values.
3. Do not put a user value into a `style` attribute or a `<style>` block without strict validation. CSS can load URLs and change the page.
4. Accept only an allowlist of values, such as a known color token, when users choose a style.
5. Do not use `@import` or `url()` with another site's address. Host the files with the site.
6. Keep styles compatible with a content security policy that blocks inline styles. Use classes, not `style` attributes.

## Security review checks

- No user value reaches a `style` attribute, a `<style>` block, or `url()` without an allowlist.
- No external stylesheet, font, or image URL is present without approval.
- CSS does not hide data that the user must not see.

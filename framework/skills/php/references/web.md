# Rendering and requests

1. Render HTML through templates. Keep permission checks, database work, and business rules out of templates.
2. Encode every value in a template for its context. See [security.md](security.md#output).
3. Deliver essential page styles in the HTML head, not the footer.
4. Defer scripts that depend on parsed HTML.
5. Add partial-update (AJAX or fetch) endpoints only when the workflow needs them.
6. Apply the same validation and authorization to full-page and partial requests.
7. Filter read results before rendering HTML, JSON, or cached responses.
8. Mark user-specific responses as private in cache headers.
9. Keep a full-page path where navigation or recovery needs one.
10. Use the `html` and `css` skills, if installed, when PHP renders markup or changes class names.

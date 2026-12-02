# HTML review checks

Run these alongside the security checks in [security.md](security.md).
If a framework skill is in use, also run its review checks, and accept its documented replacements.

- Elements match their meaning. One `main`. Headings are in order.
- Actions use `<button>`. Navigation uses `<a href>`. No click handlers on `div` or `span`.
- Each field has a linked visible label. Groups use `fieldset` and `legend`. User fields have `autocomplete`.
- Errors are text next to their fields, linked with `aria-describedby`.
- Each meaningful image has `alt` text. Decorative images use `alt=""`.
- Each control has a name, and icon-only controls have `aria-label`.
- ARIA is used only where no native element works, and states such as `aria-expanded` change with the control.
- Dialogs use `<dialog>`, close with Escape, and return focus.
- Each `id` is unique, and each reference to an `id` points to a real element.
- No `<table>` or `<iframe>` is used for layout.
- Zoom is not blocked. Images have `width` and `height`.
- html-validate and axe ran. Commands and exit codes are recorded.

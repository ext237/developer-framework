# Forms

**Goal:** each person can fill in the form, understand each error, and fix it without losing work.

## Fields

1. Link each `<label>` to its field with `for` and `id`.
2. Group related fields, such as radio buttons, in a `<fieldset>` with a `<legend>`.
3. Use the right `type`: `email`, `tel`, `url`, `number`, `date`, `password`, `search`.
4. Add an `autocomplete` value to fields about the user: `name`, `email`, `street-address`, `current-password`, `new-password`.
5. Show "required" in the label text. Add the `required` attribute too.
6. Put the format and the limits in visible help text before the user submits. Link it with `aria-describedby`.
7. Keep the form's `method` and `action` in the HTML, so it works before scripts load.

## Errors

1. Validate on the server each time. Browser validation is only for usability.
2. Keep the values that the user typed when the form returns with errors. Do not return passwords.
3. Show each error as text next to its field. Link it with `aria-describedby`.
4. Set `aria-invalid="true"` on a field only while it has an error.
5. For a long form, show an error summary at the top with a link to each field. Move focus to the summary.
6. Write the error as a fix: "Enter a date in the form 2026-12-31", not "Invalid input".

## Buttons

1. Name the submit button for its action: "Save changes", "Send request". Not "Submit".
2. Prevent a double submit. Disable the button while the request runs, and show the progress.
3. Ask for confirmation before an action that deletes data or cannot be undone.

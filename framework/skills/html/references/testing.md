# Testing

**Goal:** each page is valid, each person can use it, and the server refuses each request that the page hides.

Run the browser and accessibility tests with the `web-testing` skill. Record the results in the QA document.

1. Run html-validate on changed HTML files. Record the command and the exit code.
2. Run axe on each page and each screen state: empty, loading, normal, error, and open dialogs.
3. Do the manual accessibility checks in the `web-testing` skill: keyboard, focus, screen reader, zoom, color, motion, and errors.
4. Test each form: labels, groups, required fields, error messages, and kept values after an error.
5. Test each data-changing form with an allowed user and a denied user.
6. Change a record ID and add a privileged field to a submitted form. The server must refuse both.
7. Put script text, such as `<script>alert(1)</script>`, into each text field. The page must show it as text.
8. Check that no response contains data that the current user must not see.

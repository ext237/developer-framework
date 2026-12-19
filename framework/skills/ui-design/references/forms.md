# Form layout

**Goal:** the user completes the form in one pass, in the expected order, with few errors. Each error tells the user what to change.

The field styles are in the `css` skill's `references/layout.md`. The markup rules are in the `html` skill.

## Structure

1. Use the project's **Form layout**. The default is one column, with each label above its field. Users skip and misread fields in two-column forms.
2. Put two or three short, related fields on one line only when users expect it. An example is city, state, and postal code.
3. Keep each label near its field. A label beside its field fails on narrow screens and with long translations.
4. Do not use the placeholder as the label. It disappears when the user types.
5. Do not use floating labels, unless the project's **Form layout** says so and they pass the tests below.
6. Ask only for data that the task needs. Each extra field lowers the completion rate.
7. Put the fields in the order that users think of them: name, then address, then payment.

## Groups

1. Group related fields in a `<fieldset>` with a `<legend>`, such as "Delivery address".
2. Put more space between groups than between fields: `--section-gap` between groups, `--gap-field` between fields.
3. For a long form, split it into steps of related groups. Show the steps with the step indicator in the `ui-components` skill.
4. For a settings page, group by topic, and save each group, or save the page with one button. Do not mix the two methods.

## Field width

1. Make the field width match the expected answer. The width tells the user how much to type.
2. Give a fixed-length answer, such as a year, a field 1 or 2 characters wider: `inline-size: 6ch`.
3. A name, an email, or an address gets a medium field, such as `max-inline-size: 30rem`.
4. Do not stretch each field to the full width of a wide screen.
5. On a narrow screen, each field can be full width.

## Help, required fields, and errors

1. Put help text between the label and the field, and connect it with `aria-describedby`.
2. Mark required fields with the word "Required", or mark optional fields with "Optional". Use the method that marks fewer fields. Explain the mark once, at the top.
3. Check each field when the user leaves it, only after it has a value. Do not show an error while the user types the first time.
4. Put each error message below its field, with an icon and the danger color. Say what to change: "Enter a date after 1 March 2027."
5. On submit, show an error summary at the top with a link to each field. Move focus to the summary.
6. Keep the user's data after an error. Do not clear the form.
7. Some rules are known before the user types, such as password rules. Show a list of these rules as the help text of rule 1.
   Mark each rule as met while the user types. This list shows progress, so rule 3 does not apply to the marks.
   Show each mark as text and an icon, not with color only. Connect the list to the field with `aria-describedby`.
   Do not announce each change while the user types. Show errors for unmet rules with rules 3 and 4.

## Buttons

1. Put the submit button below the last field.
2. Name the button for the action: "Create account", not "Submit".
3. Use the project's **Order of buttons in a form**. The default is the primary action first, at the start edge of the fields.
4. Do not add a Reset button.
5. Keep the button enabled for a user with permission when form input is invalid. On submit, show the errors.
6. When the user lacks permission, use the [permission state rules](../SKILL.md#permission-states).

## Tests

1. Complete the form with a keyboard only. The focus order matches the visual order.
2. Submit the empty form. The summary lists each error, and each link moves to its field.
3. With a screen reader, each field reads its label, its help text, its required state, and its error.
4. Check at 320px and at 200% zoom. Labels wrap, and no field overflows.
5. Fill each field with a long real value. Each field shows the value without a cut-off.
6. Type into a field that has a list of rules. Each rule shows as met when the value meets it, and no error shows before the user leaves the field.

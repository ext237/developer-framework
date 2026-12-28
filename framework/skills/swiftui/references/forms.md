# Forms and text input

**Goal:** a person fills in each form with the fewest taps, and never loses what they typed.

## Fields

1. Give each field a visible label. A placeholder is not a label: it goes away when the person types.
2. Set `textContentType` on each field that the system can fill: `.username`, `.password`, `.newPassword`, `.oneTimeCode`, `.emailAddress`, `.telephoneNumber`, and the address types.
3. Set the keyboard for the value: `.keyboardType(.emailAddress)`, `.numberPad`, `.decimalPad`, or `.URL`.
4. Turn off autocorrection and capitalization for names of accounts, codes, and email addresses.
5. Use `SecureField` for passwords. Do not show a password in a preview, a log, or a screenshot.
6. Set `.submitLabel` on each field, and move focus to the next field with `@FocusState` and `.onSubmit`.
7. Use the system pickers for dates, colors, photos, and files. Do not make a picker of your own.

## Sign-in

1. Support passkeys with `ASAuthorizationController` when the server supports them.
2. Add the associated domain (`webcredentials:`) so that Password AutoFill offers the saved password.
3. Let the person paste into each field, also into code fields.
4. Show a "Forgot password" path in the app.

## Validation

1. Check each field when the person leaves it, or when they submit. Do not show an error while the person still types.
2. Show the error next to the field, in text. Say what to change: "Enter a date after today."
3. Move focus to the first field with an error. Post a VoiceOver announcement with the error.
4. Keep the values after a failed check or a failed save.
5. The service checks the values again. A check in the view is for the person, not for security.

## The keyboard

1. Keep the focused field visible above the keyboard. Test it on the smallest supported iPhone.
2. Let the person close the keyboard: `.scrollDismissesKeyboard(.interactively)`, or a done control in the toolbar.
3. On iPad and Mac, make the main action work with the Return key.

## Unsaved changes

1. When a sheet or a screen has unsaved changes, block the swipe that closes it: `.interactiveDismissDisabled(hasChanges)`.
2. Ask before the changes are lost. Give "Save", "Discard", and "Cancel".
3. Save a long form as a draft when the app goes to the background.

Sources: [Entering data](https://developer.apple.com/design/human-interface-guidelines/entering-data), [Text fields](https://developer.apple.com/design/human-interface-guidelines/text-fields), [Password AutoFill](https://developer.apple.com/documentation/security/password-autofill), [Passkeys](https://developer.apple.com/documentation/authenticationservices/public-private-key-authentication).

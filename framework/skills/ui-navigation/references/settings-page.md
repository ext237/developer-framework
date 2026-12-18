# Settings page

**Goal:** users find each setting without help, see what it does, and know when their change is saved.

The `settings` skill controls the register, the scopes, and the permissions. This file controls the page.
For a desktop or mobile app, follow the platform's settings pattern first. The `ui-design` skill's platform map lists them.

## Find the page

1. Put Settings in the normal navigation for a signed-in user. Use the label "Settings", or a gear icon with the accessible name "Settings".
2. Do not hide a setting behind a route or a command that users must remember.
3. Keep view options that users change often, such as sort order, next to the content that they change.
4. A shortcut to a setting in another place changes the same stored value. Do not store a second copy.
5. Each interface location in the settings register must work as written.

## Organize the page

| Content | Use |
| --- | --- |
| A small number of related settings | One page with headings |
| A few separate groups | Tabs on one page. The `ui-components` skill has the tab pattern. |
| Many groups, or separate administration areas | Section navigation, with one route for each section |
| So many settings that users cannot find them | A search of the settings that the user can change, with section navigation |

1. Group settings by what the user wants to do: Profile, Appearance, Notifications, Security, Integrations.
2. Do not group by the database design.
3. Show only the groups that the user has permission to use.
4. Keep personal settings, account administration, and system administration in separate areas.
5. Show the current account or role when a user can change between them.
6. Use real links for separate routes. Use the tab pattern only for tabs inside one page.
7. Do not put a tab row inside a tab row. Do not let a tab row wrap to a second line.
8. Keep the URL of each section the same between releases.

## Controls

Each control comes from **Design choices** in `docs/project/patterns.md`. Use the same control for the same type of value on each page of the app.

| Value | Row in Design choices | Default |
| --- | --- | --- |
| On or off | Control for on or off | A labeled switch |
| One choice of 5 or fewer | Control for one choice of 5 or fewer | Radio buttons |
| One choice of more than 5 | Control for one choice of more than 5 | A select |
| A date | Control for a date | A date field |
| Text or a number | None | A labeled input, with the units and the allowed range |

1. Give each control a visible label, and a description when the effect is not clear from the label.
2. Show the inherited value when a higher scope sets it, and who can change it.
3. A disabled control says why it is disabled.

## Saving

1. Use the project's **Saving on a settings page**. Use one save model for each group of settings, and keep it.
2. Save at once only for a safe setting whose result the user can see, such as the theme.
3. Use a Save button for settings that must be checked together.
4. Show the saving, saved, and failed states. Announce them to screen readers.
5. Keep the user's changes after an error. Show the error next to the control.
6. Warn before the user leaves a page with changes that are not saved.
7. A reset goes back to the default or the inherited value. Say which.
8. Ask for confirmation before a change that deletes data or cannot be undone. Ask for the password again when the security policy requires it.

## Tests

1. Find each setting from the main navigation, with its interface location in the register.
2. Use only a keyboard. Reach each control, change it, and save.
3. Check the saved, failed, and unsaved-changes states with a screen reader.
4. Check the page at 320 CSS pixels and at 200% zoom.
5. Compare each control with **Design choices**. No setting uses a different control for the same type of value.

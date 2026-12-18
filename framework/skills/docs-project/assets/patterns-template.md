# Pattern register

The design choices of this project, and one entry for each interface behavior that repeats. Agents read this file before they write interface code.

Save the copy as `docs/project/patterns.md`, and delete this line. Setup does this step for a web project.

The rules are in the `docs-project` skill's `references/patterns.md`.

## Design choices

One row for each need. The app uses one choice for each need, on each screen. Delete a row that the project does not need.

| Need | Choice | Status | Source |
| --- | --- | --- | --- |
| Component library | The files of the `ui-components` skill | Default | Framework |
| Design values: colors, spaces, sizes, shadows, motion | The project's tokens file | Default | Framework |
| Icons | One icon set. Name the set here with the first icon. | Default | Framework |
| Control for on or off | A switch: `<input type="checkbox" role="switch">` with a label | Default | Framework |
| Control to select more than one item, or to agree to terms | Checkboxes | Default | Framework |
| Control for one choice of 5 or fewer | Radio buttons | Default | Framework |
| Control for one choice of more than 5 | A select | Default | Framework |
| Control for a date | `<input type="date">` | Default | Framework |
| Order of buttons in a form | The primary action first, at the start edge | Default | Framework |
| Order of buttons in a dialog, a card, or a toolbar | The primary action last, at the end edge | Default | Framework |
| Confirmation before a delete | A dialog that names the item. The button names the action, such as "Delete invoice". | Default | Framework |
| Words for an action | "Delete" destroys the data. "Remove" takes an item out of a list and keeps the data. | Default | Framework |
| Form layout | One column. The label is above its field. | Default | Framework |
| Saving on a settings page | One Save button for each group. Save at once only for a safe setting whose result the user can see. | Default | Framework |
| Target size | 44px (2.75rem) for each button, tab, navigation item, and form control, and for each target on a touch screen | Default | Framework |
| Density | Comfortable | Default | Framework |
| Dark theme | Yes. The app follows the system setting. | Default | Framework |
| Gradients, glass, and glow | None | Default | Framework |
| Position of a toast | The bottom of the window, at the inline end. On a narrow screen: the bottom, across the width. | Default | Framework |
| Time and number of toasts | 6 seconds or more. 3 toasts or fewer at a time. | Default | Framework |
| Navigation on a narrow screen | Behind one menu button | Default | Framework |
| Groups in a menu | Each group opens independently | Default | Framework |
| Hover on an icon button | A round background behind the icon | Default | Framework |
| Hover on a row | A highlight across the row | Default | Framework |
| Method for motion | CSS transitions and animations | Default | Framework |

## Behaviors

One row for each behavior that more than one screen uses. Use the project code in the ID, such as `JAMES-P01`. Each row has an entry below the table. The `docs-project` skill's `references/patterns.md` has an example entry.

| ID | Behavior | Status | Call |
| --- | --- | --- | --- |

# Generic interface patterns

Read this file when you design or review an app screen, and when the owner says that a screen looks generic or "made by AI".
Each pattern below is common in generated interfaces. Each one adds something to the screen that the user does not need.

## The test for each effect

Give each effect a job. It tells the user what is happening, where they are, or what they can do.
An effect with no job goes. Effects include motion, glow, gradients, blur, extra borders, labels, and icons.
For a brand or marketing page, the `brand` skill can give a reason from the brand brief. An app screen needs a reason from its task.

## Patterns and fixes

| Pattern | What to do |
| --- | --- |
| A small uppercase label, often in a monospace font, above each heading | Remove it. Keep a label only when it gives data, such as a step number or a category. |
| Implementation details in the interface text: library or service names, internal state names, record IDs, "loaded from the API", debug text | Write each string for the user's task. Put technical details on a diagnostics or about page only. |
| A pulsing dot or a "live" sign on data that does not change, or on a state that is always true | Animate a status only while it changes, such as "Syncing". Show a badge only for a state that needs attention. |
| An indigo or purple primary button, a diagonal gradient, or a blurred color background, from no design decision | Use the accent from the project's tokens. Use flat fills. |
| The color that came with the starter template or the UI kit, still the main color | Pick the accent for this product, and record the reason in the tokens file. |
| A shadow in the accent color around a card or a button | Use the neutral shadows from the elevation tokens. |
| A sparkle or a magic-wand icon on a button, often for an AI feature | Name the action in the label. Use an icon only when it shows the action. |
| Each row or feature card opens with an icon on a pale, round-cornered tile | Use a plain icon where it helps people scan. Leave it out where the text is enough. |
| A card that gets larger when the pointer is on it | Keep the size and position. The `ui-motion` skill's hover rules give other effects. |
| A card inside a card for content that has no levels, or a colored stripe on one edge of each card | Show the groups with white space and headings. Add a thin rule only when space is not enough. Nested cards are for data with levels, as in the `ui-hierarchy` skill. |
| An emoji as the icon of a heading, a link, a list item, or a button | Use an icon from the project's one icon set, or no icon. |
| Promotional words in app text, such as "supercharge", "elevate", or "unleash", or a hint that repeats the button label | Say what the control does, in plain words. Remove a hint that adds no data. |
| A greeting at the top of each screen, such as "Welcome back, Sam!" | Use the space for the user's next task, or for status that needs action. |
| A cheerful error with no cause, such as "Oops! Something went wrong" | Name the failure and the next step for the user. The `ui-notifications` skill has the rules. |
| A generic button label, such as "Submit", "OK", or "Continue" | Use a verb and its object: "Save draft", "Send invoice". |
| A number in the code that looks like data, such as "10,000+ teams", "99.9% uptime", or "4.9 stars" | Show only numbers from real data, with their source. Remove the others. |
| The "refined" look that many tools now make. An olive or clay accent on an off-white page. `//` marks in headings. Serif headings next to tiny code-font labels. | Choose the fonts and colors from the product's purpose, the platform, and the users. |

## Mobile screens

These patterns make a mobile app feel like a web page in a phone frame. Use the platform's own behavior.

| Pattern | What to do |
| --- | --- |
| The system back gesture turned off, or replaced by custom code | Keep the system back gesture. Use the platform's current back API. |
| A text field that the keyboard covers | Move or scroll the content so that the field and its button stay visible. |
| Content under the notch, the camera, or the home indicator | Keep content inside the safe area. Only backgrounds extend to the edges. |
| A long list that builds each row at the start | Use the platform's lazy or recycled list. |
| A drawer menu for a few main sections | Use a tab bar for three to five main sections. |
| An action that shows only on hover | Show the action, or put it in a menu that a tap opens. Touch screens have no hover. |
| Text with a fixed size | Let the text scale with the system text size. Test with the biggest text setting. |

## Checks

1. For each effect on the screen, name its job. Remove each effect with no job.
2. Read each string as a user who does not know the code. No string names a library, a service, an internal state, or an ID without a user reason.
3. Each animated status changes while the user looks at it.
4. No emoji is used as an icon. All icons come from one set.
5. No card is inside a card, unless the data has levels.
6. No text uses promotional words, and no hint repeats its control's label.
7. No screen opens with a greeting. Each error says what failed and what to do. Each button says what it does.
8. Each number that looks like data comes from real data.
9. On a mobile screen, do the "Mobile screens" checks. Use the largest system text size, and open the keyboard.

# Space, proportion, and grids

**Goal:** the screen has a steady rhythm. Space shows which items belong together, and each size comes from a small set of values.

The spacing tokens and the layout code are in the `css` skill: `references/layout.md` and `references/flex-grid.md`.

## Spacing rhythm

1. Use the spacing tokens of the project. The default base is 4px. Each spacing token is a multiple of 4px (0.25rem).
2. Use 8px steps for most layout space. Use the 4px steps only inside small parts: an icon gap, a badge, a dense field.
3. Space inside a group is smaller than the space around the group. A card's padding is smaller than the gap between cards, or equal to it.
4. A heading is closer to the content it introduces than to the content above it.
5. Set the space once, on the parent's `gap`. Do not add margins to the children.
6. Use the spacing table by relationship in the `css` skill's `references/layout.md`.

## Density

| Density | Row height | Use for |
| --- | --- | --- |
| Comfortable | 2.75rem (44px) or more | Touch screens, forms, public sites |
| Compact | 2.25rem (36px) | Data tables and toolbars for expert users on desktop |

1. Use the project's **Density**. The default is comfortable.
2. Change density with tokens, such as `--control-height` and `--space-*`. Do not restyle each component.
3. Keep each target at the project's **Target size**. When compact density needs a smaller target on desktop, write that size in the row. No target is smaller than 24px. The default for a touch screen is 44px.

## Proportion

Use one ratio for related sizes, so the sizes look related.

| Ratio | Name | Use for |
| --- | --- | --- |
| 1.125 to 1.2 | Major second to minor third | Text sizes in a dense app |
| 1.25 | Major third | Text sizes in most apps. The `css` type scale is close to it. |
| 1.333 to 1.5 | Perfect fourth to perfect fifth | Headings on content and marketing pages |
| 1.618 | Golden ratio | Large display text, a hero area, a sidebar and main area split |

1. The golden ratio is one option, not a law.
2. Use the golden ratio for a two-part split when nothing else sets the sizes: about 38% and 62%.
3. Do not force content into a ratio. The content width and the reading width come first.
4. Use common image ratios. Avatars are 1:1, photos and cards are 4:3 or 3:2, and video is 16:9. Set them with `aspect-ratio`.

## Grids

| Screen type | Grid |
| --- | --- |
| App with navigation | A sidebar of fixed width and a flexible main area. See the `ui-navigation` skill. |
| Dashboard | An auto grid of cards with a minimum card width, such as 18rem |
| Content page | One column at the reading width (`--measure`), with wide items that break out |
| Marketing page | 12 columns on wide screens, 4 on narrow screens |
| Settings or detail page | A label column and a value column on wide screens. One column on narrow screens. |

1. Keep the main text at 45 to 75 characters per line. Wide screens get more space around it, not longer lines.
2. Give the main content a maximum width, such as 80rem. A table can scroll inside it.
3. Line up the start edge of headings, text, fields, and tables in one area.
4. Use the same outer margin on each screen: `--page-padding`.
5. Design for 320px first, then add columns at the widths where the content needs them.

## Alignment

1. Align text to the start edge. Do not justify or center blocks of more than two lines.
2. Center only short items: a title on an empty state, an icon, a one-line message.
3. Align numbers in a table to the end edge, with tabular numbers.
4. Align an icon with the first line of its text, not the center of a block.

## Tests

1. Measure the gaps in one area. Each gap is a spacing token.
2. Check that items in a group are closer to each other than to the next group.
3. Check at 320px, 768px, and 1280px. The grid changes where the content needs it, and lines stay readable.
4. Count the start edges in one area. Each extra edge has a reason.

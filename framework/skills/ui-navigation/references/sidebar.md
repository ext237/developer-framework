# Sidebar

**Goal:** a side menu shows icons and labels when it is open, and icons only when it is collapsed. Each destination stays reachable, with the same name, in both states.

Files: [../assets/sidebar/sidebar.html](../assets/sidebar/sidebar.html), [../assets/sidebar/sidebar.css](../assets/sidebar/sidebar.css), [../assets/sidebar/sidebar.js](../assets/sidebar/sidebar.js).
For groups and tree lines, also read [nested-menu.md](nested-menu.md).

## Structure

```text
nav.sidebar [aria-label, data-expanded]
    button.sidebar__toggle [aria-expanded, aria-controls]
    ul.sidebar__list
        li > a.sidebar__link [aria-current] > icon + span.sidebar__label
        li > button.sidebar__disclosure + div.sidebar__region > ul    (a group)
```

## States

| State | Width | Labels | Groups |
| --- | --- | --- | --- |
| Open | `--sidebar-expanded`, 16rem | Visible | Open or closed |
| Collapsed | `--sidebar-compact`, 4rem | Hidden visually. Screen readers still read them. | Hidden |
| Narrow screen, closed | Full width | The list is hidden. | Hidden |
| Narrow screen, open | Full width | Visible | Open or closed |

1. The toggle button sets `data-expanded` on the `nav` and `aria-expanded` on itself.
2. The toggle button has a fixed name, such as "Main menu". `aria-expanded` gives its state. Do not change the name.
3. When the sidebar is collapsed and the user selects a group button, open the sidebar and the group.
4. When the sidebar collapses while focus is in a group, move focus to the toggle button.
5. Under 48rem, start collapsed. The asset's script does this.
6. When the sidebar width changes the main layout, the parent must be a flex or grid container. Use an overlay when the change of width disturbs the content.

## Labels

1. Hide labels with the visually-hidden technique, not with `display: none`. The link keeps its name.
2. To fade the labels in, use the sidebar label entrance in the `ui-motion` skill. Apply it to the label only.
3. Long labels wrap. Do not cut them off without a full-text alternative.

## Tooltips in the collapsed state

1. In the collapsed state, show each label in a tooltip on hover and on keyboard focus. Use the tooltip in the `ui-components` skill.
2. Put the tooltip outside the rail, beside the icon, on the side toward the content.
3. Do not show label tooltips when the sidebar is open. The label is already visible.
4. A `title` attribute is not a tooltip. Keyboard and touch users do not get it.

## Badges

A badge, such as an unread count, belongs to one link.
In the collapsed state it sits at the icon's top corner. In the open state it sits at the end of the row.
Follow the badge reference in the `ui-components` skill. Show one badge for each state, never two during a change.

## Tests

1. Open and collapse with a pointer, a keyboard, and touch. Each link keeps its name and order.
2. Collapse while focus is in a group. Focus moves to the toggle button.
3. In the collapsed state, select a group button. The sidebar opens and the group opens.
4. Press the toggle button five times in two seconds. The final state matches the last press.
5. At 320 CSS pixels, the list is hidden until the user opens it. Nothing scrolls sideways.
6. With a screen reader, the toggle says "expanded" or "collapsed", and the current page says "current page".

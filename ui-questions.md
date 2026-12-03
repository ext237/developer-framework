# UI skills: questions for the owner

Each question has a default. The skills use the default until you decide.

## Q1. Chart library

The `ui-charts` skill uses plain SVG and CSS. A library needs your approval.

- A. Plain SVG and CSS only. (Default.)
- B. Allow one library for complex charts, such as Chart.js or D3. Name it.
- C. Allow a library for each project, with approval each time.

## Q2. Tree and treemap layout math

A node-link tree, a radial tree, and a treemap need layout math. The skills give the formulas and ask for approval before a library.

- A. Keep the formulas, and approve a library for each project. (Default.)
- B. Name one approved library, such as `d3-hierarchy`.

## Q3. Tree table keyboard model

The `ui-hierarchy` skill starts with a native table and disclosure buttons. It gives the full arrow-key model only as rules, with no asset.

- A. Keep it as rules. (Default.)
- B. Add a tested `tree` or `treegrid` asset, with HTML, CSS, and JavaScript.

## Q4. Printed hierarchy reports

`ui-hierarchy/references/reports.md` covers printed and PDF output of each hierarchy.

- A. Keep it. Your projects make printed reports. (Default.)
- B. Remove it. Your projects do not print hierarchies.

## Q5. Glass and glowing surfaces

These are in the `ui-motion` skill, but they do not move. They share its visual-effect rules.

- A. Keep them in `ui-motion`. (Default.)
- B. Move them to `ui-components`.
- C. Remove them.

## Q6. Drag and drop on the stage board

The stage board moves records with a button. Drag and drop is optional, with no asset.

- A. Buttons only. (Default.)
- B. Add a drag-and-drop asset that keeps the button for keyboard users.

## Q7. Tooltip positioning

The tooltip asset uses the Popover API and a short positioning script. CSS anchor positioning can replace the script when your browsers support it.

- A. Keep the script. (Default.)
- B. Use CSS anchor positioning, with the script as a fallback.

# UI skills: questions for the owner

Each question has a default. The skills use the default until you decide.

## Q1. Chart library

The `ui-charts` skill uses plain SVG and CSS. A library needs your approval.

**Decided:** setup picks the level from the developer's goals and records it. Static charts use plain SVG and CSS. Interactive charts use Chart.js. Charts that users change directly use D3. With no record, use plain SVG and ask before a library. Done in `ui-charts/SKILL.md`.

## Q2. Tree and treemap layout math

**Decided:** use D3. `d3-hierarchy` computes the positions and `d3-zoom` gives zoom and pan. D3 has the ISC license, which permits use in products that are sold. Done in `ui-hierarchy`.

## Q3. Tree table keyboard model

**Decided:** add a tested `treegrid` asset for task groups and folder-like rows. Done in `ui-hierarchy/assets/treegrid/`.

## Q4. Printed hierarchy reports

**Decided:** keep `ui-hierarchy/references/reports.md`. It loads only for print and PDF tasks.

## Q5. Glass and glowing surfaces

**Decided:** a new `ui-design` skill holds the static visual rules: attention, color and themes, composition, form layout, elevation, and surfaces. Glass and glow moved there from `ui-motion`. The `css` tokens template now has light and dark colors, status colors, shadows, and layers.

## Q6. Drag and drop on the stage board

The stage board moves records with a button. Drag and drop is optional, with no asset.

- A. Buttons only. (Default.)
- B. Add a drag-and-drop asset that keeps the button for keyboard users.

## Q7. Tooltip positioning

The tooltip asset uses the Popover API and a short positioning script. CSS anchor positioning can replace the script when your browsers support it.

- A. Keep the script. (Default.)
- B. Use CSS anchor positioning, with the script as a fallback.

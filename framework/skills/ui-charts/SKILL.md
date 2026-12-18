---
name: ui-charts
description: Accessible charts drawn with SVG and CSS - bar and progress bars, donuts, line charts, sparklines, and gauges, with optional entrance animation. Use when adding, changing, or reviewing a chart, a metric card, or a progress display.
license: MIT
metadata:
  author: "Joe Lippeatt"
  copyright: "Copyright (c) 2026 Joe Lippeatt"
  source: "https://github.com/ext237/developer-framework"
  notice: "Keep the license and copyright notice in each copy of this skill."
---

# UI charts

**Goal:** each chart shows the true values. Each user can get the same information without the chart, and motion never changes the data.

The `html`, `css`, and `javascript` skills apply. For motion tokens, use the `ui-motion` skill.
Class and token names in this skill are examples. Use the project's recorded convention.

## Choose the chart

| Question | Chart | Read |
| --- | --- | --- |
| How do amounts compare across categories? | Bars, vertical or horizontal | [references/bar.md](references/bar.md) |
| How far along is one task, or how do a few rows compare on one scale? | Horizontal progress bars | [references/bar.md](references/bar.md) |
| What share of one total does each part have? Five parts or fewer. | Donut | [references/donut.md](references/donut.md) |
| How does a value change over time? | Line, or a sparkline in a card | [references/line.md](references/line.md) |
| Where is one value between a minimum and a maximum? | Gauge | [references/gauge.md](references/gauge.md) |

When the parts of a whole are more than five, use bars. When a hierarchy has sizes, use the treemap in the `ui-hierarchy` skill.
## Chart level

| Project goal | Level |
| --- | --- |
| Static charts that show values: reports, dashboards, metric cards | Plain SVG and CSS, with this skill's assets |
| Interactive charts: hover details, filters, legends that hide a series, live updates | Chart.js |
| Charts that users change directly: drag points, zoom, brush a range, custom layouts | D3 |

Chart.js has the MIT license and D3 has the ISC license. Both permit use in products that you sell. Keep the license notice with the code you ship.
The rules and tests in this skill apply at each level. A library chart still needs a caption, a text summary, and a data table.

Start from [assets/chart-template.html](assets/chart-template.html) and [assets/chart-template.css](assets/chart-template.css).

## Always

Nothing overrides these rules.

1. Compute each shape from the real data and the chart's scale. Do not invent, round up, or fill in values.
2. Show a gap for a missing value. Show zero as zero, with no minimum visible size.
3. Start each bar at zero. Draw negative values from the zero line.
4. Put each chart in a `<figure>` with a `<figcaption>` that gives the title, the unit, and the time period.
5. Give the main point in text, such as "Sales rose 12% in March".
6. Give the data as a table or a list. When it is there, mark the SVG `aria-hidden="true"`.
7. Do not show meaning with color only. Use direct labels, a legend with text, or patterns.
8. Give each shape a contrast of 3:1 or more against the background and its neighbors.
9. Show empty, loading, and error states in text. Do not draw an empty chart as if it had data.
10. Under reduced motion, show the final chart at once.
11. Tooltips only repeat information. Each value is also in the table or in a label.

## Method

Use the choices in `docs/project/patterns.md`. A value in this skill is a default. Never change a project to agree with a default.

1. Use a single `<meter>` or `<progress>` for one value with a known range.
2. Animate the entrance once. On a data update, show the new values at once.
3. Use the chart level in the project's setup record. When there is no record, use plain SVG and CSS, and ask the owner before you add a library.

## Tests

1. Run the checks in the chart's reference file.
2. Compare each shape to the data: the largest value, the smallest value, zero, a negative value, and a missing value.
3. Run axe. With a screen reader, read the caption, the summary, and the table.
4. Check the chart in grayscale and in forced colors. Each series is still distinct.
5. Check at 320 CSS pixels and at 200% zoom. Labels do not overlap or get cut off.
6. With reduced motion, the final chart shows at once.

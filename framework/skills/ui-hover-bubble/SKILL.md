---
name: ui-hover-bubble
description: Add optional rounded hover backgrounds to compact controls without changing their layout. Use only for an approved interface scope.
---

# Hover Bubble

## Scope

Use this optional skill only when the project owner selects it for the affected component. Follow the installed accessibility, coding, and design standards. Do not activate other design skills automatically. Use existing project design tokens and native controls where practical. Do not add dependencies without approval.

## Reference observation

The compact rail displays rounded backgrounds around individual icons, including the selected control. Use the visual idea without treating hover as selection.
The implementation procedure below is a reusable interpretation, not a claim about the video's source code or timing.

## Procedure

1. Reserve a stable hit area for each control. Add a rounded decorative background inside it.
2. Apply the background on supported pointer hover and provide distinct keyboard focus feedback. Use project color, radius, and motion tokens.
3. Keep the current, pressed, disabled, and focus states distinguishable. Do not change application state on hover.
4. Keep the decoration out of hit testing and accessibility semantics. Do not rely on hover for labels or necessary actions.
5. Use an immediate background change when reduced motion is requested.

## Verification

Test pointer entry and exit, keyboard focus, touch, disabled and selected states. Verify that targets do not shift or obscure neighbors.
Record observed results through the approved project verification process. See [W3C reduced motion guidance](https://www.w3.org/WAI/WCAG22/Techniques/css/C39).

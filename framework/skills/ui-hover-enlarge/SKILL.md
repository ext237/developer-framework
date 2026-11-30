---
name: ui-hover-enlarge
description: Add optional subtle icon or text enlargement to controls without resizing their hit area. Use only for an approved interface scope.
---

# Hover Enlarge

## Scope

Use this optional skill only when the project owner selects it for the affected component. Follow the installed accessibility, coding, and design standards. Do not activate other design skills automatically. Use existing project design tokens and native controls where practical. Do not add dependencies without approval.

## Reference observation

The compact navigation shows a localized enlargement of the active or pointed-at icon area. The exact trigger and scale cannot be established from the recording.
The implementation procedure below is a reusable interpretation, not a claim about the video's source code or timing.

## Procedure

1. Select the approved icon or text part to enlarge. Keep the outer interactive control and hit area fixed.
2. Apply a small transform scale to the inner content on supported hover; use project motion and scale tokens. Keep the content legible and prevent overlap or clipping.
3. Do not animate layout dimensions or font size. Keep focus, selection, and disabled states independent.
4. Keep text enlargement optional and omit it if readability or truncation is affected. Do not infer a selection change from pointer movement.
5. Disable the transform under reduced motion. Preserve visible feedback without movement.

## Verification

Test pointer entry and exit, rapid movement, keyboard focus, touch, zoom, text clipping, and reduced motion. Verify the hit area remains stable.
Record observed results through the approved project verification process. See [W3C reduced motion guidance](https://www.w3.org/WAI/WCAG22/Techniques/css/C39).

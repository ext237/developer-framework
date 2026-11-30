---
name: ui-disclosure-progressive-labels
description: Reveal optional labels and secondary details as available interface space increases. Use only for an approved interface scope.
---

# Disclosure Progressive Labels

## Scope

Use this optional skill only when the project owner selects it for the affected component. Follow the installed accessibility, coding, and design standards. Do not activate other design skills automatically. Use existing project design tokens and native controls where practical. Do not add dependencies without approval.

## Reference observation

The sidebar reveals workspace text, navigation labels, project names and counts, upgrade details, and account text as it expands.
The implementation procedure below is a reusable interpretation, not a claim about the video's source code or timing.

## Procedure

1. Identify essential controls, accessible names, and optional visible details. Keep essential actions available in compact mode or through an explicit accessible alternative.
2. Use the approved expansion state as the single source of truth. Keep names available to assistive technology even when the visible labels are absent.
3. Remove hidden interactive content from the focus order. Do not hide a focused control without providing a logical focus destination.
4. Reveal text and optional details using a layout that prevents clipping or unreadable intermediate states. Use project transition tokens only if selected.
5. Keep labels and actions synchronized with the current state. Provide immediate disclosure without motion when requested.

## Verification

Test compact and expanded modes, keyboard traversal, accessible names, text zoom, long labels, touch, and rapid reversal.
Record observed results through the approved project verification process. See [W3C reduced motion guidance](https://www.w3.org/WAI/WCAG22/Techniques/css/C39).

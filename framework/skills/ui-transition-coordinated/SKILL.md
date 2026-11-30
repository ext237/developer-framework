---
name: ui-transition-coordinated
description: Coordinate related interface transitions without delaying changes to application state. Use only for an approved interface scope.
---

# Transition Coordinated

## Scope

Use this optional skill only when the project owner selects it for the affected component. Follow the installed accessibility, coding, and design standards. Do not activate other design skills automatically. Use existing project design tokens and native controls where practical. Do not add dependencies without approval.

## Reference observation

The sidebar width, selection shape, labels, and contextual rail change together in the recording. Exact durations and easing are not known.
The implementation procedure below is a reusable interpretation, not a claim about the video's source code or timing.

## Procedure

1. Identify the state change and the participating visual elements. Keep one authoritative state and define start and end styles for each element.
2. Use shared project duration and easing tokens. Prefer native CSS transitions for simple changes; use approved tools only when necessary.
3. Commit semantic state and functional changes immediately. Use animation only to communicate the change. Avoid timer-based activation and avoid sequencing unrelated effects.
4. Prefer opacity and transform where appropriate; use a bounded layout transition only when needed. Interrupt or retarget transitions when the user changes state again.
5. Provide an immediate final state with prefers-reduced-motion. Avoid flashing, repeated decorative movement, and unnecessary motion.
6. Test actual responsiveness with the target project's approved tools before accepting the interaction.

## Verification

Test rapid reversal, resize, keyboard and touch input, reduced motion, and final state consistency. Check that animation does not delay user actions or cause unintended layout changes.
Record observed results through the approved project verification process. See [W3C reduced motion guidance](https://www.w3.org/WAI/WCAG22/Techniques/css/C39).

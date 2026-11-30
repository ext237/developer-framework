---
name: ui-surface-glass
description: Create a translucent glass-like surface with an optional backdrop filter and a readable opaque fallback. Use only for an approved interface scope.
---

# Surface Glass

## Scope

Use this optional skill only when the project owner selects it for the affected component. Follow installed accessibility, coding, and design standards. Do not activate other design skills automatically. Use existing project tokens and native controls where practical. Do not add dependencies without approval.

## Reference observation

The second sidebar uses a translucent dark surface over a blue and purple background. The background remains visible through the panel and subtle borders separate regions. The video does not establish the actual blur implementation, opacity, or CSS values.

## Procedure

1. Identify the surface boundary and the content behind it. Use a translucent background color from the project palette and a subtle border. Keep the opacity on the surface background, not on the entire container or its text.
2. If supported and approved, apply a bounded backdrop blur to the surface. Use project tokens for tint, opacity, border, radius, and blur. Suggested starting values for a dark theme are a dark tint at 65 percent opacity and a 12 px backdrop blur; adjust against representative backgrounds.
3. Define an opaque, readable fallback before adding the enhanced treatment. Use feature detection for unsupported backdrop filters. Do not depend on blur for text contrast or meaningful borders.
4. Verify contrast against the lightest, darkest, and busiest expected backgrounds. Increase tint opacity or use an opaque surface if needed. Preserve visible focus, control boundaries, and forced-colors compatibility.
5. Avoid nested backdrop filters or unnecessary full-screen blur. Check rendering performance on the supported device classes. Do not animate blur or add motion as part of this skill.
6. Keep the surface independent of navigation, hover, and disclosure skills. Apply the project's approved alternative if transparency is disabled or the environment cannot render it reliably.

## Verification

Test against representative light, dark, and high-detail backgrounds. Check contrast, focus indicators, fallback without backdrop-filter, forced colors, responsive layout, and rendering performance. Verify that content opacity is unaffected.
Record observed results through the approved project verification process.

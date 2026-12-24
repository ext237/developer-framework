---
name: docs-gui-design
description: Write and approve GUI and UX specifications before task planning.
license: MIT
metadata:
  author: "Joe Lippeatt"
  copyright: "Copyright (c) 2026 Joe Lippeatt"
  source: "https://github.com/ext237/developer-framework"
  notice: "Keep the license and copyright notice in each copy of this skill."
---

# GUI design documents

Read [the UX rules](../docs-features/references/ux.md). Use the existing UX template and feature folder. Do not create a second UX document.

## Approval gate

1. Write a UX document when the feature adds or changes screens, controls, states, or user flows that need design decisions.
2. Record the reason when no UX document is needed.
3. Start UX design during feature drafting when useful. Use the approved feature requirements for final review.
4. Define each screen, state, interaction, feedback, and accessibility behavior. Apply the platform's accessibility rules. Include keyboard operation, focus, assistive technology, text scaling, contrast, and reduced motion where supported.
    Describe each screen's layout, containers, and control order. For Apple interfaces, use `apple-ui-design`. For web, use the web UI skills. For CLI, use `cli`.
5. Review the UX document against the feature requirements and shared interface patterns. Resolve each blocking gap.
6. Obtain owner approval before writing the task map or task files. Link the approved UX document from the feature spec.
7. Review software design and UX together when both are needed.

Write the documents with the `asd-ste100` skill.

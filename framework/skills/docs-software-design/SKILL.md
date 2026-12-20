---
name: docs-software-design
description: Write and approve software design specifications before task planning.
license: MIT
metadata:
  author: "Joe Lippeatt"
  copyright: "Copyright (c) 2026 Joe Lippeatt"
  source: "https://github.com/ext237/developer-framework"
  notice: "Keep the license and copyright notice in each copy of this skill."
---

# Software design documents

Read [the design rules](../docs-features/references/design.md). Use the existing DESIGN template and feature folder. Do not create a second design document.

## Approval gate

1. Check the design triggers for each feature.
2. Record the reason when no design document is needed.
3. Write the required design after feature approval. Define modules, data, contracts, errors, security controls, and test entry points.
4. Review the design against the feature requirements and project architecture. Resolve each blocking gap.
5. Obtain approval under the design rules before writing the task map or task files.
6. Link the approved design from the feature spec. Tasks cite its decisions. Do not make the same decision in each task.

Write the documents with the `asd-ste100` skill.

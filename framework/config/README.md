# Project configuration templates

These optional templates belong at the target project root when selected during setup.
They do not configure this framework source repository.

| Source | Target | Use |
| --- | --- | --- |
| [.editorconfig](.editorconfig) | `.editorconfig` | Shared text encoding, line endings, and whitespace settings |
| [.gitattributes](.gitattributes) | `.gitattributes` | Git text-file normalization; select only for Git projects |

## Supervisor installation

1. Inspect existing root and nested configuration before proposing changes.
2. Preserve existing approved settings and applicable tool-specific exceptions.
3. Tailor defaults to the approved project conventions and selected technology guides.
4. Record source, target, proposed changes, and verification in the installation plan.
5. Install selected files at the target root after plan approval.
6. Merge approved additions into existing files. Do not overwrite existing configuration blindly.
7. Verify the resulting settings with the project's approved tools.

Do not copy this README into the target root.
The editor template's `root = true` stops inheritance from parent directories. Confirm that this matches the project setup.
Check whitespace-sensitive files before applying trailing-whitespace removal.
Adding Git attributes can affect line-ending normalization. Do not include unrelated file renormalization in a bounded task.
These templates do not install formatters or select language-specific indentation.
Use the selected technology guides and existing approved formatter configuration for those choices.

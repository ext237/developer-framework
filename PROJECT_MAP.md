# Project map

## Architecture

This repository is a reusable source catalog for agent-assisted software projects.
The setup procedure selects installable rules and tools for a target project.
The framework does not implement a target application's runtime behavior.

## Paths and owners

| Path | Responsibility |
| --- | --- |
| `START_HERE.md` | Setup and adoption procedure |
| `AGENTS.md` | Source repository agent instructions |
| `framework/standards/` | Installable role and shared standards |
| `framework/skills/` | Installable agent skills |
| `framework/config/` | Optional configuration templates |
| `maintenance/` | Source-only maintenance and verification |
| `maintenance/tests/` | Tests of the framework's scripts. For this repository only. |

The project owner authorizes material policy, license, dependency, and approval changes.
Source maintainers preserve target project authorization boundaries.

## Verification

Use [maintenance instructions](maintenance/README.md) for focused source verification.
Use the [shared tool catalog](framework/standards/shared/tools/README.md) for target-project checker commands.
Never copy the maintenance tests into an installed project.

# Framework Setup and Maintenance

This directory contains sources and procedures for installing and maintaining ASD-STE instructions. Normal coding agents in installed projects do not need this directory.

## Start a project

1. Give the LLM the root [`START_HERE.md`](../START_HERE.md).
2. Follow [`PROJECT_SETUP.md`](PROJECT_SETUP.md) to inspect the target repository and select applicable files.
3. Read [`SETUP_DECISIONS.md`](SETUP_DECISIONS.md) for the approved setup behavior.
4. Use [`standards_template.md`](standards_template.md) to create a complete guide for an unsupported technology.
5. Take only required project resources from the catalog. Use [`sources/`](sources/) for generic project-root text configuration.

Do not copy this directory into the target project. Do not copy unrelated technology guides, checks, workflows, or templates.

The setup agent must create `PROJECT_MAP.md` and `DEPENDENCY_REGISTER.md` at the target root and obtain the authorized human's approval. The target project has its own `AGENTS.md`, `PROJECT_MAP.md`, `DEPENDENCY_REGISTER.md`, and `asdst-project.json`. The setup agent creates and validates those files from actual project evidence. No empty examples may be installed as if they are approved documents.

The setup agent must establish the required CI and review process, inspect available repository enforcement, and obtain a human readiness decision. Agent-level instructions do not replace server-side branch protection.

## Framework maintenance

See [`UPDATES.md`](UPDATES.md) for recorded changes and [`VERIFICATION.md`](VERIFICATION.md) for the historical package audit and its limits.

Verification records that describe earlier complete-template copying are historical. The active installation procedure is `PROJECT_SETUP.md`.

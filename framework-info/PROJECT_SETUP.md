# Human-Guided Project Setup

**Audience:** The human developer and the LLM that the developer directs to install ASD-STE.

**Purpose:** Install only the standards and tools that a new or existing project requires. This is a setup procedure, not a coding-agent task.

## 1. Confirm the target

1. Ask whether the project is new or existing.
2. Ask for the target repository URL and the intended integration branch.
3. Verify repository identity and available read and write permissions.
4. Inspect the repository tree, its agent instructions, active toolchain, CI configuration, and existing protection rules.
5. Do not read credentials or transmit private source code to an unapproved service.
6. For existing projects, use a separate setup branch. Do not overwrite existing project instructions without reconciling them.
7. Ask only for information that inspection cannot establish reliably.

Do not start implementation work during setup.

## 2. Select technologies

1. Identify languages, frameworks, databases, runtime targets, package managers, deployment targets, and test tools.
2. Present the detected technology list for confirmation. Let the developer add or remove technologies.
3. Select the relevant files from `docs/technologies/` and their documented dependencies.
4. Select applicable shared standards, agent rules, QA materials, and checks.
5. Exclude unrelated guides and tools. Do not copy `framework-info/` into the target.
6. If a required technology guide is missing, research current authoritative sources and create a human-readable guide using [the standards template](standards_template.md). Review the result before accepting it.
7. Do not invent a tool version, compatibility claim, or formatter command.

## 3. Determine coding conventions

1. Examine representative first-party source files. Exclude dependencies, generated files, minified assets, caches, and vendor code.
2. Distinguish consistent conventions from isolated differences and inconsistent legacy code.
3. Ask a single question per affected technology only when a meaningful difference exists between the detected style and framework guidance:

   - **Use recommended industry standards (default).** Apply the selected framework conventions to future code. Leave existing code unchanged.
   - **Use my existing coding style.** Generate or update the project's human-readable technology standards document to reflect reliably detected conventions. Apply it to future code. Leave existing code unchanged.

4. Make the selected convention the project standard. Record its source in `asdst-project.json`.
5. If existing code is inconsistent, offer a separate code-cleanup project. Do not normalize the repository during installation.
6. Preserve platform-required names and public contracts. Keep security, correctness, accessibility, and test requirements separate from formatting choices.
7. Ask the human when the observed style cannot be determined reliably.

Do not make style decisions based on third-party code.

## 4. Configure agents and permissions

1. Ask whether the project uses one agent, multiple agents, an orchestrator, independent reviewers, or human-only review.
2. Define agent roles, isolated branches or worktrees, allowed files, required approvals, and handoff rules.
3. Identify who may assign tasks, approve dependencies, merge PRs, and authorize releases.
4. Require independent review where the retained rules require it. A writing agent cannot approve its own change.
5. Record intentional exceptions and their human approver. Do not silently weaken mandatory safety gates.

## 5. Assemble the selected sources

1. Use root `AGENTS.md` as the role entry point. Adjust its links to match retained files.
2. Install selected files from `framework/standards/` under the target's `standards/` directory.
   Retain the selected role entry points and every required supporting guide.
   Retain applicable files from `docs/standards/`, `docs/qa/`, `docs/technologies/`, and `tools/` at their recorded paths.
   These catalogs remain sources for the current installation process.
   Rewrite source-root references beginning with `framework/standards/` to installed references beginning with `standards/`.
   Resolve every other document and executable reference against its recorded destination.
   Preserve relative role links and remove the supervisor's source-only setup section after recording the installed setup location.
3. Retain every transitive document or executable dependency needed by a selected rule or tool. Remove references to unselected resources only when the resulting instructions remain accurate.
4. Install project-local `.editorconfig` and `.gitattributes` from [source files](sources/), then apply the approved project conventions.
5. Keep existing native formatter and linter settings when they meet the approved project rules. Configure the missing ones with the selected guides.
6. Create root `PROJECT_MAP.md` with actual owners, directories, workflows, and entry points. Obtain human approval.
7. Create root `DEPENDENCY_REGISTER.md` with approved direct components, source, purpose, version policy, review date, and approver. Account for transitive components with lockfiles or an SBOM. Obtain human approval.
8. Create root `asdst-project.json` with framework source revision, selected guide paths, tool paths, coding-style decisions, and project overrides. Include the installation decision record.
9. Do not install incomplete or placeholder guides. Do not overwrite project content without a recoverable change history.
10. Keep setup and template-maintenance material in this repository's `framework-info/`, not in the working project.

## 6. Test and secure the workflow

1. Define isolated test environments and real formatter, lint, source, unit, integration, security, and documentation commands for the selected toolchain.
2. Align required acceptance gates with `framework/standards/agents/supervisor/DELIVERY_GATES.md` and the project's actual test obligations.
3. Install and exercise CI checks before implementation or integration merges. A missing required runner is NOT VERIFIED, not PASS.
4. Configure branch protection or rulesets when the platform supports enforcement. Include required checks, required review, restricted merges, and authorized release roles.
5. Verify controls through the provider API or settings. Do not infer protection from the presence of a CI workflow.
6. Where server-side controls are unavailable, configure available local hooks, CI, and supervised human gates. Record the enforcement gap and explain that agent instructions cannot prevent direct pushes.
7. Recommend stronger repository controls when applicable. Do not describe an agent rule as equivalent to platform protection.
8. The initial setup branch may establish CI and protection before the readiness gate. This exception does not authorize ordinary feature implementation.
9. Confirm that a deliberately failing check blocks acceptance through the available enforcement path.
10. Run document checks and resolve broken relative references in the installed files. Run the retained tools and tests against the final setup revision.

## 7. Complete the handoff

1. Show a short summary of selected technologies, agent roles, installed files, recorded standards, enforcement status, and unresolved risks.
2. Obtain the human's approval of the project map, dependency register, and readiness decision.
3. Merge the setup change only through the authorized process.
4. Provide the exact command to clone or fetch and check out the approved project revision locally.
5. Identify the installed `AGENTS.md` as the normal entry point for coding agents and the orchestrator.
6. Do not declare Ready for Development while any required setup check is failed or unverified.

**Approval rule:** Routine file decisions do not require repeated human prompts. Ask for authorization for meaningful scope, security, access, dependency, or release risks. Keep an auditable record of changed files and decisions.

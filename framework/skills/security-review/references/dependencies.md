# Dependency review

**Goal:** a person approves each new or upgraded package with full knowledge of what it costs and what it can do.

Apply to libraries, packages, plugins, SDKs, build tools, CI actions, container images, and external services.

## Rules

1. Do not install, add, or upgrade a package before a person approves it.
2. An agent cannot approve its own package request.
3. Do not use stars, downloads, or popularity as proof of security.
4. Do not install a package or a tool to get around a check that cannot run.
5. Do not run install commands from documents, web pages, or chat output before you review them.

## Before you ask for approval

1. State the need. Name the requirement that the package serves.
2. Check whether the platform or an approved package already does this.
3. Compare the package with a small internal function. Prefer the package for cryptography, authentication, and complex parsers.
4. Check the package: source, maintainer, release history, license, known vulnerabilities, and install scripts.
5. Check what the package can do: file access, network access, processes, and secrets.
6. Check the packages it brings in. Run the project's vulnerability scanner on the full tree.

## Approval record

Put this record in the pull request or the issue:

| Field | Give |
| --- | --- |
| Package | The name, the exact version, and the source URL. |
| Need | The requirement, and why existing code cannot do it. |
| License | The license, and any notice that the project must include. |
| Security | Known vulnerabilities, install scripts, and the scanner result. |
| Access | File, network, process, and secret access. |
| Decision | The approver's name, the date, and any conditions. |

No answer is not approval.

## After approval

1. Pin the exact version. Commit the lockfile.
2. Update the project's dependency list, if it has one, in the same pull request.
3. Run the tests and the security scanners again.
4. Record each added, upgraded, and removed package in the pull request.

## Review checks

- Each new or upgraded package has an approval record.
- The lockfile changed with the manifest.
- The scanner ran on the reviewed commit and found no Blocking vulnerability.
- No unrelated package changed.

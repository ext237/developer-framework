# Dependency register

## Inventory

The source catalog has no committed application package manifest or lockfile.
Selected checkers rely on external runtimes and project-approved analysis tools.
This document identifies known prerequisites, not a verified resolved runtime inventory.
Exact resolved versions, licenses, notice obligations, and security evidence remain subject to verification.

| Name | Resolved version | Scope | Why needed | Official upstream URL | License | Notice obligations | Last security review (UTC) | Result and evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| None |  |  | No bundled application package is identified in the source catalog. |  |  |  |  | Resolved environment inventory remains NOT VERIFIED. |

## External prerequisites

| Component | Supported or selected version | Purpose |
| --- | --- | --- |
| Python | Python 3; Python 3.10+ for the repository checker | Selected Python checkers and maintenance tests |
| PHP | PHP 8+ | PHP structure helper |
| Node.js | Project-approved compatible version | JavaScript and TypeScript structure helper |
| TypeScript | Project-approved resolved version | Parser used by the JavaScript and TypeScript helper |
| jsonschema | Optional approved compatible version | Source maintenance schema tests |
| Git | Optional approved compatible version | Git workflow and revision inspection |

Install external tools only under the selected dependency approval policy.
Record exact versions, provenance, license and notice evidence for each selected tool.
See the [dependency standard](framework/standards/shared/dependencies.md).

# Dependency report

**Goal:** the owner sees the version, the security status, and the reliability of each dependency before the owner approves the install.

Write one report for each request. The request can have one dependency or many, such as the missing tools at setup.

## Before the checks

1. State the need. Name the requirement or the task that needs the dependency.
2. Check whether the platform, the standard library, or an approved dependency already does the work.
3. Compare the dependency with a small function in the project. Prefer a dependency for cryptography, authentication, and complex parsers.

## Checks

Do each check from a current source. Record the source and the date. Commands for each source are in [package-managers.md](package-managers.md).

| Check | Pass |
| --- | --- |
| Current version | The recommended version is the latest stable release from the official registry or release page. |
| Release age | The recommended version is 7 days old or older. |
| Install command | The install command gives the recommended version, from the official source in the skill's `docs` field or the registry. |
| Vulnerabilities | No open advisory for the recommended version. Sources: OSV and the GitHub advisory database. |
| Maintenance | A release or a commit in the last 12 months. The repository is not archived. The package is not deprecated. |
| Reliability | Regular releases. Issues get answers. More than one maintainer is better. Give the OpenSSF Scorecard score when one exists. |
| Ownership | No change of owner or maintainer without an announcement. No reports of a malicious release. |
| Name | The name is the official name. The name is not a near copy of a popular name. |
| Install scripts | The package has no install scripts, or the report says what the scripts do. |
| New dependencies | Each dependency that the package brings in. Run the vulnerability check on the full tree. |
| License | The license, and any notice that the project must include. The license is compatible with the project license. |
| Access | File, network, process, and secret access that the package gets. |

For an installed tool, also compare the installed version with the latest stable release. Recommend an update when the installed version is older.

## Stop conditions

Do not recommend a dependency when one of these is true. Give an alternative, or a way without the dependency.

1. An open advisory for the recommended version, and no fixed version.
2. The repository is archived, or the package is deprecated or yanked.
3. No release and no commit in the last 24 months.
4. A report of a malicious release, or a change of owner with no announcement.
5. The name is a near copy of a popular name, or the install source is not the official source.
6. An install script downloads or runs code that the report cannot explain.
7. The license is not compatible with the project license.
8. A security check is NOT CHECKED.

Between 12 and 24 months with no release, the verdict is RECOMMENDED WITH CONDITIONS. Say why.

## Verdicts

| Verdict | Meaning |
| --- | --- |
| RECOMMENDED | Each check passed. |
| RECOMMENDED WITH CONDITIONS | Each security check passed. The report names the condition, such as an install script or a slow release history. |
| NOT RECOMMENDED | A stop condition is true. The report gives the alternative. |
| NOT CHECKED | A check did not run, such as with no network access. Never offer the install. |

## Format

Give each dependency in this format. The values are examples.

```text
Name: examplelib (PyPI), needed for DEMO-002-R03 (read the export file)
Site: https://github.com/example/examplelib
Already available: the standard csv module cannot read the format.
Version: 4.2.1. Latest stable release, released 2026-11-02. Source: pypi.org, checked 2026-12-04.
Release age: 32 days. Pass.
Install: uv add "examplelib==4.2.1". Gives 4.2.1. Pass.
Vulnerabilities: none for 4.2.1. Sources: OSV, GitHub advisories, checked 2026-12-04.
Maintenance: last release 2026-11-02. Repository active, not archived.
Reliability: release each 2 months. 3 maintainers. OpenSSF Scorecard 7.4.
Ownership: no change. No reports of malicious releases.
Install scripts: none. Wheel files only.
New dependencies: 2 (examplecore 1.8.0, idna 3.10). No advisories.
License: MIT. Compatible. Keep the license file.
Access: reads the files that the project gives it. No network access.
Not checked: none.
Verdict: RECOMMENDED
```

Put the stop conditions and the NOT CHECKED items first, so the owner sees them.

## Ask the owner

After the report, give the owner these choices:

1. Install all the RECOMMENDED dependencies now.
2. Choose the dependencies to install.
3. Install none now. The owner installs them later with the commands shown.

Offer the install only for RECOMMENDED and RECOMMENDED WITH CONDITIONS. For each NOT RECOMMENDED item, give the alternative.
Use choice buttons when the agent's interface has them. Otherwise, use a numbered list.
No answer is not approval. Record the owner's decision, with the name and the date.

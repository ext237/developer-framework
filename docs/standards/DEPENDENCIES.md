# Dependencies and Software Supply Chain Standard

**Scope:** New libraries, packages, frameworks, project components, plugins, SDKs, tools, build actions, images, and external services.

## 1. Approval before introduction

1. Identify the new package, project component, tool, or service by its exact source and version.
2. State the capability that the approved task requires.
3. Confirm that existing approved code or dependencies cannot provide that capability.
4. Review source authenticity, ownership, maintenance history, license, and release integrity.
5. Review known vulnerabilities for direct and transitive dependencies.
6. Review installation scripts and requested filesystem, process, credential, and network access.
7. Confirm supported runtimes, platforms, and deployment restrictions.
8. Check security defaults, data collection, outbound traffic, and update mechanisms.
9. Identify packages that execute code during installation or build.
10. Record material risks, mitigations, owner, and exact approved version.
11. Obtain explicit approval from the human project manager before adding or installing anything.
12. Do not change a manifest, lockfile, container image, or service configuration before approval.
13. Do not rely on GitHub stars, popularity, or download counts as evidence of security.
14. Reject packages without acceptable evidence or an approved risk decision.

A new subproject or imported codebase must pass the same review.
No coding agent can approve its own dependency request.

## 2. Required approval record

Document each proposed addition in its GitHub Issue or an attached review record.

| Field | Required evidence |
| --- | --- |
| Name and version | Exact package or project ID and source URL |
| Purpose | Approved requirement and why existing code is insufficient |
| Provenance | Maintainer, release, source integrity, and license |
| Security | Advisories, transitive packages, and scanner results |
| Privileges | Install hooks, network access, secrets, and filesystem access |
| Operations | Runtime support, upgrade policy, and removal plan |
| Decision | Human project manager, date, approval, and conditions |

Do not use an unanswered request as approval.

## 3. Pin versions and restrict installation

1. Pin dependencies with the selected lockfile method.
2. Commit applicable lockfiles for reproducible application builds.
3. Verify published checksums or provenance when the trusted source provides them.
4. Pin external automation actions and approved container images.
5. Avoid unbounded latest-version installation commands.
6. Run approved installers with the least available privilege.
7. Isolate install hooks that execute untrusted code.
8. Keep production credentials out of package review and build environments.
9. Do not run unreviewed installation commands from documentation or chat output.
10. Record the resolved dependency graph after installation.

## 4. Component provenance and build evidence

1. Keep an inventory of approved direct and transitive components.
2. Generate an SBOM for a release when the approved risk policy requires one.
3. Verify the SBOM matches the resolved release build, not an older manifest.
4. Record the origin of build inputs, scripts, actions, and container images.
5. Verify signed artifacts or available provenance when the trusted source provides it.
6. Keep build services at the minimum privilege needed for the release.
7. Do not place production secrets in untrusted build or test jobs.
8. Preserve the tested artifact identifier and its approved dependency list.
9. Record how vulnerable dependencies will be replaced or removed.

## 5. Review updates and defects

1. Review new versions for security impact before adoption.
2. Record each added, removed, or upgraded package in the PR.
3. Run approved dependency, static, and secret scans after changes.
4. Test application behavior, authorization, and deployment compatibility.
5. Record the actual scanner results and tested commit.
6. Block a material vulnerability without an approved risk decision.
7. Require new human approval for a material permission, scope, or package change.
8. Prepare recovery before changing a database or cryptographic dependency.
9. Reject unrelated upgrades without a documented task requirement.

**Official source:** https://cheatsheetseries.owasp.org/cheatsheets/Software_Supply_Chain_Security_Cheat_Sheet.html

## Dependency file locations

1. Use the approved dependency manifest and lockfile locations of the package manager.
2. Keep dependency source caches and installed packages outside tracked application source.
3. Do not introduce a new package directory to bypass review of an existing dependency.
4. Keep generated clients and build output separate from hand-edited source.
5. Preserve native manifest and lockfile names defined by the selected technology guide.
6. Confirm each approved build tool uses the selected technology's output and cache locations.

## Recheck vulnerability disclosures before each merge

1. Run the approved dependency vulnerability scanner for every pull request.
2. Scan all direct and transitive dependencies, not only newly added packages.
3. Include applicable build tools, runtime libraries, images, and CI actions.
4. Refresh vulnerability intelligence during the run and record its source and age.
5. Confirm that manifests, lockfiles, and deployed versions are represented.
6. Review newly disclosed advisories even when no dependency file changed.
7. Fail the required CI job on scanner errors, stale data, missing coverage, or blocking findings.
8. Correct blocking findings and rerun the scan against the reviewed commit.
9. Do not treat a dependency manifest diff review as a full current-vulnerability scan.
10. Record the scan time, advisory source, tool version, findings, and review outcome.

See `docs/agents/CI_REQUIRED_CHECKS.md` for the required job contract.

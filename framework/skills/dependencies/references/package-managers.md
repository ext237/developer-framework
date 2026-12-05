# Package managers

**Goal:** you find the current version from the official source, and you install that exact version with no unwanted scripts.

Each lookup command reads data only. It does not install or change anything.
When a command cannot reach the network, the check is NOT CHECKED.

## Sources for each check

| Check | Source |
| --- | --- |
| Versions and release dates | The registry. Also `https://api.deps.dev/v3/systems/<system>/packages/<name>`. Systems: `npm`, `pypi`, `go`, `maven`, `cargo`, `nuget`. The version with `"isDefault": true` is the registry's default version. |
| Vulnerabilities | OSV, in the command below. Also the GitHub advisory database: `gh api -X GET /advisories -f ecosystem=<ecosystem> -f affects=<name>` |
| Repository status | `gh api repos/<owner>/<repo> --jq '{archived, pushed_at}'` |
| Latest release of a repository | `gh api repos/<owner>/<repo>/releases/latest --jq '{tag_name, published_at}'` |
| OpenSSF Scorecard | `https://api.securityscorecards.dev/projects/github.com/<owner>/<repo>` |

The OSV check for one version:

```sh
curl -s https://api.osv.dev/v1/query \
    -d '{"version": "4.2.1", "package": {"name": "examplelib", "ecosystem": "PyPI"}}'
```

An empty answer `{}` means no known advisory. OSV ecosystem names: `PyPI`, `npm`, `Packagist`, `NuGet`, `Go`, `crates.io`, `Maven`, `SwiftURL`.

## Python

| Task | Command |
| --- | --- |
| Latest version and dates | `curl -s https://pypi.org/pypi/<name>/json`. Read `info.version`, `info.yanked`, and the upload time of each release. |
| Add | `uv add "<name>==<version>"`. With pip: `pip install --only-binary :all: "<name>==<version>"`, then update the requirements file. |
| Install in CI | `uv sync --locked` |
| Audit | `pip-audit` |

`--only-binary :all:` installs wheel files only, so no package build code runs. When a package has no wheel, say so in the report.
For a wait in uv, set `exclude-newer` to a date 7 days in the past.

## JavaScript and TypeScript

| Task | Command |
| --- | --- |
| Latest version and dates | `npm view <name> dist-tags.latest time --json` |
| Add | `npm install --save-exact --ignore-scripts <name>@<version>` |
| Install in CI | `npm ci --ignore-scripts` |
| Audit | `npm audit` |

Put `save-exact=true` and `ignore-scripts=true` in the project's `.npmrc`.
With pnpm, set `minimumReleaseAge: 10080` in `pnpm-workspace.yaml`. The value is in minutes: 10080 is 7 days.
`npx <tool>` can download and run a package. Give the exact version: `npx <tool>@<version>`.

## PHP

| Task | Command |
| --- | --- |
| Latest version and dates | `composer show --all <vendor>/<name>`, or `https://repo.packagist.org/p2/<vendor>/<name>.json` |
| Add | `composer require --no-scripts <vendor>/<name>:<version>` |
| Install in CI | `composer install --no-scripts` |
| Audit | `composer audit` |

List each allowed Composer plugin in `config.allow-plugins` in `composer.json`. Do not allow all plugins.

## C# and .NET

| Task | Command |
| --- | --- |
| Latest version | `https://api.deps.dev/v3/systems/nuget/packages/<name>` |
| Add | `dotnet add package <name> --version <version>` |
| Lock file | Set `RestorePackagesWithLockFile` to `true`. Commit `packages.lock.json`. |
| Audit | `dotnet list package --vulnerable --include-transitive` |

## Swift

1. Find the latest release on the package's repository: `gh api repos/<owner>/<repo>/releases/latest`.
2. Use `.package(url: "<url>", exact: "<version>")` in `Package.swift`.
3. Commit `Package.resolved`.

## Command-line tools

| Source | Latest version | Notes |
| --- | --- | --- |
| Homebrew | `brew info --json=v2 <formula>`. Read `versions.stable`. | Compare with the latest release on the tool's own site or repository. A formula can be behind. |
| winget | `winget show --id <id>` | Compare with the tool's own release page. |
| Linux distribution packages | The distribution's package page | Often old. Prefer the tool's official package or release, and say so in the report. |
| Install script from the tool's site | Download the script. Read the script. Then run the script. | Never pipe a download into a shell. |

## Container images

1. Use an official image or an image from a verified publisher.
2. Pin the image by digest: `<image>:<tag>@sha256:<digest>`. Keep the tag for people to read.
3. Get the digest from the registry: `docker buildx imagetools inspect <image>:<tag>`.
4. Apply the same 7-day wait to a new tag.

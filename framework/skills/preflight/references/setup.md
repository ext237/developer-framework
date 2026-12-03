# Setup preflight

**Goal:** the owner installs only the tools that the project needs, and only tools that are safe now.

## Steps

1. Run the script with `--setup`. It lists each tool of the selected skills, installed or missing.
2. Remove the tools whose "When" condition does not apply to the project. Say which, and why.
3. Check the security status of each remaining tool. See the checks below.
4. Ask the owner about the missing tools that are safe. Use one message, in the format below.
5. Tell the owner about each tool that is not safe, installed or missing. Recommend a fix or a replacement.
6. Run the script again after the owner installs tools. Record the result.

## Security checks

Check each tool against current sources. A tool that was safe when the framework was written can be unsafe now.

1. Known vulnerabilities: search the GitHub advisory database and the CVE list for the tool and its version.
2. Maintenance: a release or a commit in the last 12 months. An archived project is not maintained.
3. Source: the install command uses the official package from the official site in `docs`.
4. Ownership: no recent change of owner without an announcement, and no reports of malicious releases.
5. For an installed tool: the installed version has no open vulnerability. An update fixes it, or a replacement does.

Say which sources you checked, and the date. When you cannot check a source, say so. Do not report the tool as safe.

## Ask the owner

Give each tool in this format:

```text
Name: Gitleaks (required by security-review)
URL: https://github.com/gitleaks/gitleaks
What it does: Finds passwords, keys, and tokens in the code and the Git history.
Security status: No open advisories. Last release 2026-10-14. Checked 2026-12-03.
Install: brew install gitleaks
```

Then give the owner these choices:

1. Install all the safe tools now.
2. Choose the tools to install.
3. Install none now. The owner installs them later with the commands shown.

Use choice buttons when the agent's interface has them. Otherwise, use a numbered list.
Give the link to each tool's site, so the owner can read about it first.

## After the owner answers

1. Install only the tools that the owner approved. Run one install command at a time, and show its output.
2. Stop when an install fails. Show the error, and ask the owner what to do.
3. Run the preflight script again. Report the result.
4. Record the owner's answer for each tool. Do not ask again about a tool that the owner refused, unless a skill now requires it.

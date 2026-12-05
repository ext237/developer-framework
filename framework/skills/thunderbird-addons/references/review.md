# Review checks

Use these checks when a change adds or changes a file of a Thunderbird add-on. Also use the checks in [security.md](security.md).

- `browser_specific_settings.gecko.id` did not change after the first upload.
- `version` is higher than the last upload. `strict_min_version` matches the tested versions.
- A new add-on uses Manifest V3. A move from Manifest V2 has the owner's approval.
- Each new permission has a use in the code and the owner's approval.
- Each event listener in the background script is added at the top level. State is in storage, not in global variables.
- The change uses WebExtension APIs. Each new Experiment has the owner's approval and no WebExtension API does the same task.
- Each Experiment uses the standard places for options and menus, and does not make Thunderbird stop or slow down.
- Each new third-party library is a release version, with no changes, and has a dependency report.
- Each new third-party library has an entry in `VENDOR.md` or `package.json`.
- The change adds no feature that the listing does not describe.
- The change was tested in a test profile, in the current release and the current ESR.

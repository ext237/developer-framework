# Distribution

**Goal:** users install the plug-in easily, and each release is the reviewed code.

## Package

1. Rename the plug-in folder to `.lrplugin` for a release.
2. Leave out tests, `spec/`, `.git`, logs, notes, and development files.
3. Make a zip file of the `.lrplugin` folder. Users unzip the file, and add the folder in the Plug-in Manager.
4. Keep the Lua source readable. Ship compiled Lua (`luac` output) only with the owner's approval. Compiled Lua must match Lua 5.1.
5. Sign and notarize each helper program, as in [security.md](security.md).

## Adobe Exchange

1. Adobe Exchange accepts a ZXP file, or a zip file that Adobe converts to ZXP.
2. Sign the ZXP file. When a self-signed certificate fails, use a certificate from a certificate authority.
3. For automatic install, include an `.mxi` file. Its name and its extension ID must match the ZXP file name.
4. Read the current Exchange rules in the Adobe Developer Console before the first submission.
5. Ask the owner before you submit a release or change the listing.

## Updates

1. Show the version in the Plug-in Manager panel.
2. When the plug-in checks for updates, use HTTPS. Do not send photo data or user data with the check.
3. Never download and run code. Show the user the download page for the new version.

## Release checks

- [ ] `VERSION` is higher than the last release.
- [ ] `LrSdkVersion` and `LrSdkMinimumVersion` match the tested Lightroom Classic versions.
- [ ] `LrToolkitIdentifier` did not change.
- [ ] The plug-in works in the oldest supported version and the current version, on each supported system.
- [ ] The package has no development files.
- [ ] Each helper program is signed, and the macOS programs are notarized.
- [ ] The owner approved the release.

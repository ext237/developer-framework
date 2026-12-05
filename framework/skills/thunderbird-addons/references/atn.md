# Package and publish on ATN

**Goal:** each version passes the addons.thunderbird.net (ATN) review on the first submission.

## Package

1. Put `manifest.json` at the top of the zip file, not in a subfolder.
2. Use `npx web-ext build --source-dir <add-on folder>`, or zip the folder contents. Rename the file to `.xpi` when you install it from a file.
3. Leave out files that the add-on does not use: tests, `node_modules`, `.git`, source maps, notes, and copies. ATN rejects a package with many unused or duplicate files.

## Code that the reviewer can read

1. Keep your own code not minified when the build can. ATN rejects obfuscated code.
2. When a build transforms the code, such as TypeScript or a bundler, submit a source archive. Include the build steps and the tool versions. The reviewer must get the same files from the archive.
3. Use current, maintained build tools. The reviewer can ask you to replace an old or unsafe build tool.
4. Record each third-party library in `VENDOR.md`, or in `package.json` with an exact version and a lock file. Give the exact file URL of the release, such as `https://cdn.jsdelivr.net/npm/<package>@<version>/<file>`.
5. Use unpkg, jsDelivr, or the npm registry as the source. Use a GitHub raw file URL only when no other source has the file. Point the URL to a release tag.
6. A URL to a branch, a "latest" tag, or a repository page is not accepted.
7. Do not change a library file. The reviewer compares checksums.

## Listing

1. Use a name that is not the same as another add-on. Use "Thunderbird" only in the form "<Name> for Thunderbird". Do not use "Mozilla" or "Firefox" in the name.
2. Describe each feature, and each change that the add-on makes to Thunderbird or to user content.
3. Give a summary of the data that the add-on collects and sends.
4. Put the full privacy policy text in the privacy policy field when the add-on collects or sends data. A link to a policy is not accepted.
5. Write the privacy policy for this add-on only. Give the purpose, and the exact data that the add-on collects.
6. Disclose each cookie and its purpose in the privacy policy. Let the user refuse cookies, and tell the user the result.
7. Do not put external links in the description.
8. When a main feature needs a payment, select the payment option in the ATN listing. Also say so in the description.
9. Put the test instructions in the reviewer-only "Whiteboard" field. Add test account details when a feature needs an account. Use a test account, never a real one.
10. Do not list an internal or private add-on on ATN. Distribute it from the project's own site.

## Review

1. ATN reviews by hand each add-on with an Experiment, or with access to messages or contacts.
2. Answer each reviewer request within 7 days. The reviewer guide rejects a version after 7 days with no answer.
3. For a fix that the reviewer requests, upload a new version with only that fix.

## Release checks

- [ ] `version` is higher than the last upload.
- [ ] `strict_min_version` is correct. `strict_max_version` is set only for an Experiment.
- [ ] The add-on works in the current release and the current ESR.
- [ ] `web-ext lint` shows no error, and only the expected warnings in [testing.md](testing.md).
- [ ] Each permission has a use in the code.
- [ ] The package has no unused files, no remote code, and no changed libraries.
- [ ] The source archive is ready when a build transforms the code.
- [ ] The listing and the privacy policy describe each feature and the data that the add-on sends.
- [ ] The owner approved the submission.

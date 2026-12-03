# License and third-party notices

**Goal:** the project follows its own license and the license of each package that it ships.

This is not legal advice. Send each license question that is not clear to the owner.

## Project license

1. The owner chooses the license. An agent never chooses, changes, or removes it.
2. Put the full license text in `LICENSE` at the repository root. Do not shorten it.
3. For a private project, use the owner's private-use text. Do not leave the file out.
4. Keep the copyright and license text that third-party code requires. Do not remove it from copied files.
5. Name the license in the README. Use its SPDX identifier when it has one, such as `MIT` or `GPL-2.0-or-later`.

## Third-party notices

1. Add `THIRD_PARTY_NOTICES.md` when the project ships third-party code whose license requires a notice.
2. "Ships" means the code is in a release file: a bundle, an installer, a container image, or a copied file.
3. Include the packages that the direct packages bring in when they are in the release file.
4. For each package, give the name, the version, the license, and the copyright notice.
5. When a license requires its full text, include the full text or link to a copy in the repository.
6. Make the list with a license tool from [tools.json](../tools.json). Check the result by hand. A tool can miss a package or read a license wrong.
7. Make the list again for each release. Record the command and the commit.
8. An SPDX identifier alone does not prove that the project follows the license.
9. When a license can conflict with the project license, stop. Ask the owner before the release.

## Packages

The `security-review` skill's `references/dependencies.md` controls how a package is approved.
Record the package's license in the approval record.

## Sections

| Document | Headings |
| --- | --- |
| `THIRD_PARTY_NOTICES.md` | Notices, How this list is made |

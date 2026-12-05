# Review checks

Use these checks when a change adds or changes a file of a Lightroom Classic plug-in. Also use the checks in [security.md](security.md) and the `lua` skill.

- `LrToolkitIdentifier` did not change after a release.
- `LrSdkVersion` and `LrSdkMinimumVersion` match the tested versions. A newer API has a version check.
- The code uses only APIs from the SDK's API reference.
- Each slow step runs in an async task. Code that can yield uses `LrTasks.pcall`.
- Each catalog change is inside `withWriteAccessDo`, with a clear action name and a timeout. The code handles the `"aborted"` result.
- No network or file work is inside a write block. Each user action has one write block.
- Each long task shows progress, and stops when the user cancels.
- Each metadata field `id` stayed the same. A field change increases `schemaVersion`, and the field's `version` when a property changed.
- Each metadata field uses `string`, `enum`, or `url`. Searchable strings have no more than 511 bytes.
- The code uses no Lua function that Lightroom removes, such as `os.getenv` or `print`.
- Each background loop has a stop flag, and `LrShutdownPlugin` stops it.
- Large writes are in parts, with `LrTasks.yield()` between the parts.
- Dates from Lightroom are converted from the 2001 start date.
- Each develop change on SDK 15.3 or later skips photos that `isAvailableForEditing()` reports as locked.
- Each export handles a failed rendition and removes its temporary files.
- The change was tested in a test catalog, in the oldest supported version and the current version.

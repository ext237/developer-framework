---
name: lightroom-classic-plugins
description: Rules to build, test, and distribute Adobe Lightroom Classic plug-ins with the Lightroom Classic SDK and Lua 5.1 - Info.lua, SDK versions, async tasks, catalog write access, export and metadata providers, LrHttp, LrPasswords, LrTasks.execute, test catalogs, and packaging. Use when a task creates, changes, reviews, tests, or packages a Lightroom Classic plug-in (.lrplugin or .lrdevplugin).
license: MIT
metadata:
  author: "Joe Lippeatt"
  copyright: "Copyright (c) 2026 Joe Lippeatt"
  source: "https://github.com/ext237/developer-framework"
  notice: "Keep the license and copyright notice in each copy of this skill."
---

# Lightroom Classic plug-ins

**Goal:** each plug-in works in the supported Lightroom Classic versions, never damages a catalog or a photo, and protects the user's accounts.

A Lightroom Classic plug-in is a folder of Lua files that ends in `.lrplugin`, or `.lrdevplugin` during development. Only Lightroom Classic has plug-ins. The cloud Lightroom app does not.
Lightroom Classic uses Lua 5.1.

## Always apply

1. Load the `lua` skill now, before you write or review Lua code.
2. Use the current SDK from the Adobe Developer Console. Read the SDK version and the changes in the SDK's Programmers Guide, and record them.
3. Set `LrSdkVersion` to the SDK version that you build with. Set `LrSdkMinimumVersion` to the oldest Lightroom Classic version that you test.
4. Set `LrToolkitIdentifier` one time, in reverse domain form, such as `com.example.lightroom.export`. Never change it after a release.
5. Use only the SDK APIs from the SDK's API reference. Do not use APIs that the reference does not document.
6. Run each slow step in an async task: `LrTasks.startAsyncTask` or `LrFunctionContext.postAsyncTaskWithContext`. Never block the user interface.
7. Change the catalog only inside `catalog:withWriteAccessDo`. Do the network and file work before the write block, and keep the write block short.
8. Show progress with `LrProgressScope` for a long task. Check `isCanceled()`, and stop when the user cancels.
9. Use `LrTasks.pcall` in code that can yield, not `pcall`. Catch each error at the edge of the task, and show it in `LrDialogs`.
10. Store passwords and tokens with `LrPasswords`. Never store them in `LrPrefs`, in a file, or in the code.
11. Use HTTPS for each `LrHttp` request. Get the user's consent before photos or metadata leave the computer.
12. Escape each path and value in an `LrTasks.execute` command for each platform, as in [references/security.md](references/security.md). Check the exit code.
13. Never delete or overwrite a user's photo, catalog, or preset. Write exports and temporary files only to folders that the user selected or to `LrPathUtils.getStandardFilePath("temp")`.
14. Test with a test catalog and copies of photos. Never test a change on the owner's real catalog.

## Lua rules for plug-ins

These rules come from the `lua` skill. They apply also when the `lua` skill is not loaded.

1. Use only Lua 5.1 features. No `goto`, no integer division, and `unpack`, not `table.unpack`.
2. Make each variable and function `local`. The only globals are the Lightroom globals: `import`, `LOC`, `_PLUGIN`, `WIN_ENV`, and `MAC_ENV`.
3. Write each module as a file that returns one table.
4. Return `nil` and an error message for an expected failure. Call `error` for a programming error.
5. Never run text from a user, a file, or a network with `load`, `loadstring`, `loadfile`, or `dofile`.
6. Lightroom removes some standard functions, such as `os.execute`, `os.getenv`, `print`, and `debug.traceback`. Read [references/plugin-structure.md](references/plugin-structure.md) for the list.

## Run on changed files before you hand back

| Changed file | Command |
| --- | --- |
| A `.lua` file | `luacheck` and `stylua --check`, as in the `lua` skill. Set `std = "lua51"`, and declare the Lightroom globals. |
| Logic with no Lightroom API | `busted --lua=luajit`, with busted installed for Lua 5.1 |
| Any plug-in file | Reload the plug-in in a test catalog. Do the steps for the changed feature, and read the plug-in log. |

Report PASS, FAIL, or NOT RUN with a reason.

## Read more only when needed

| When the task involves | Read |
| --- | --- |
| `Info.lua`, versions, files, menus, providers, the SDK structure | [references/plugin-structure.md](references/plugin-structure.md) |
| Catalog access, tasks, progress, errors, export, metadata | [references/catalog-and-tasks.md](references/catalog-and-tasks.md) |
| Network, passwords, commands, files, user data | [references/security.md](references/security.md) |
| Load, reload, debug, log, or test the plug-in | [references/testing.md](references/testing.md) |
| Package and distribute the plug-in | [references/distribution.md](references/distribution.md) |
| Review a plug-in change | [references/review.md](references/review.md) and [references/security.md](references/security.md) |

## Tools and files

- [tools.json](tools.json): Lightroom Classic, the Lightroom Classic SDK, and LuaJIT for tests.

# Plug-in structure

**Goal:** the plug-in has a correct `Info.lua`, a stable identifier, and a clear file layout.

## SDK

1. Download the SDK from the Adobe Developer Console: Lightroom Classic, then "View downloads". An Adobe account is necessary.
2. The SDK has the Programmers Guide (PDF), the API reference (HTML), and sample plug-ins.
3. Use the API reference for each function. Each newer API has the note "First supported in version X". Check that version before you use the API.
4. Keep the SDK out of the plug-in package. Do not copy SDK files into the project unless the license permits it.

## Folder

```text
ExampleExport.lrdevplugin/
    Info.lua                  Required. The plug-in description.
    ExportServiceProvider.lua The export service, when the plug-in exports.
    PluginInfoProvider.lua    The Plug-in Manager panel.
    TextUtils.lua             A module with no Lightroom API, which busted can test.
    TranslatedStrings_en.txt  Text for each language.
```

The names in this example are suggestions. Record the project's own names, and follow them.
Rename the folder to `.lrplugin` for a release.

## Info.lua

```lua
return {
    LrSdkVersion = 15.0,
    LrSdkMinimumVersion = 14.0,
    LrToolkitIdentifier = "com.example.lightroom.export",
    LrPluginName = LOC("$$$/ExampleExport/PluginName=Example Export"),
    LrPluginInfoUrl = "https://example.com/lightroom-export",
    LrExportServiceProvider = {
        title = LOC("$$$/ExampleExport/Title=Example Export"),
        file = "ExportServiceProvider.lua",
    },
    LrPluginInfoProvider = "PluginInfoProvider.lua",
    VERSION = { major = 1, minor = 0, revision = 0, build = "1" },
}
```

The version numbers in this example are suggestions. Use the SDK version from the Programmers Guide that you downloaded.

1. `LrSdkVersion`, `LrToolkitIdentifier`, and `LrPluginName` are necessary.
2. Increase `VERSION` for each release. `build` is a string.
3. Add only the menu items and providers that the plug-in uses, such as `LrLibraryMenuItems`, `LrExportMenuItems`, or `LrMetadataProvider`.
4. Do not do slow work in `LrInitPlugin`. Lightroom runs it at start.
5. `Info.lua` can use only `string`, `LOC`, `WIN_ENV`, `MAC_ENV`, and `_VERSION`. It cannot use `import` or `require`.

## Code

1. Load SDK namespaces with `import`: `local LrTasks = import("LrTasks")`.
2. Load the plug-in's own Lua files with `require`. Lightroom loads only files in the top plug-in folder, so do not put Lua files in subfolders.
3. Do not use C modules or LuaRocks packages that need C code. Lightroom cannot load them.
4. Use `LOC("$$$/<Plugin>/<Key>=<English text>")` for each user-visible text.
5. Use `WIN_ENV` and `MAC_ENV` for code that is different on Windows and macOS. Use `LrPathUtils` for each path.
6. Check the Lightroom version at run time with `LrApplication.versionTable()` before you use an API from a newer SDK.

## Missing Lua functions

Lightroom removes some standard Lua functions. Do not use them, and add them to the luacheck configuration as not permitted:

- `collectgarbage`, `getfenv`, `setfenv`, `module`, `package`, `newproxy`, and `print`.
- In `os`: all functions except `os.clock`, `os.date`, `os.time`, and `os.tmpname`. There is no `os.execute`, `os.getenv`, `os.remove`, or `os.rename`.
- In `debug`: all functions except `debug.getinfo`. There is no `debug.traceback`.

Use the SDK functions instead: `LrTasks.execute`, `LrFileUtils.delete`, `LrFileUtils.move`, and `LrLogger`.

Use these lines in the plug-in's `.luacheckrc`:

```lua
std = "lua51"
read_globals = { "import", "LOC", "_PLUGIN", "WIN_ENV", "MAC_ENV" }
not_globals = { "collectgarbage", "getfenv", "setfenv", "module", "package", "newproxy", "print" }
```

luacheck cannot block the missing `os` and `debug` functions. Search the code for them before each review.

## Text for each language

1. A `LOC` key can have only the characters `a-z`, `A-Z`, `0-9`, and `/`.
2. Write the default text in the code with ASCII characters only. Use `^U+xxxx` for other characters.
3. Put the translations in `TranslatedStrings_<language>.txt` files in the top plug-in folder. Use UTF-8, one quoted key and text on each line, and no comments.

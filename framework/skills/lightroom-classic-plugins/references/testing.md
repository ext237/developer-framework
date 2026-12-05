# Testing

**Goal:** each change works in the supported Lightroom Classic versions, and no test touches the owner's real catalog.

## Test catalog

1. Make a test catalog: File, then New Catalog. Never use the owner's real catalog for a test.
2. Import copies of test photos. Include raw files, JPEG files, photos with no metadata, and photos with non-ASCII names.
3. Back up the test catalog before you test a metadata provider or a catalog change.

## Load and reload

1. Open File, then Plug-in Manager. Select "Add", and select the `.lrdevplugin` folder.
2. After a change, select "Reload Plug-in" in the "Plug-in Author Tools" part of the Plug-in Manager.
3. For an export plug-in, select "Reload plug-in on each export" during development.
4. Restart Lightroom after a change to `Info.lua`, to a metadata provider, or to a `TranslatedStrings` file. Reload does not read them again.
5. Reload does not stop the tasks of the old copy. A loop that the old copy started continues to run. Give each loop a stop flag, and stop the loops and close the sockets in an `LrShutdownPlugin` script.

## Log

```lua
local logger = import("LrLogger")("ExampleExport")
logger:enable("logfile")
logger:info("Export started")
```

1. Use `LrLogger` for diagnostic messages. The log folder depends on the Lightroom Classic version:
   - Version 14 and later, macOS: `~/Library/Logs/Adobe/Lightroom/LrClassicLogs/`.
   - Version 14 and later, Windows: `%LOCALAPPDATA%\Adobe\Lightroom\Logs\LrClassicLogs\`. Look also in `Documents\LrClassicLogs`, because some reports give that folder.
   - Before version 14: `LrClassicLogs` in the user's Documents folder.
2. Turn the log file on only during development, or when the user turns it on.
3. Never log a password, a token, or private metadata.

## Test each change

1. Do the steps for the changed feature in the oldest supported version and the current version of Lightroom Classic.
2. Test on macOS and Windows when the plug-in supports both.
3. Test cancel: cancel each long task, and check that the catalog is correct.
4. Test a network failure and an expired token for each online service.
5. Test the Undo step for each catalog change.

## Automated tests

1. Put the logic that does not use Lightroom APIs in separate modules. Test those modules with busted and LuaJIT or Lua 5.1.
2. Replace the Lightroom namespaces with test doubles in those tests.
3. Do the manual steps above for the parts that use Lightroom APIs.

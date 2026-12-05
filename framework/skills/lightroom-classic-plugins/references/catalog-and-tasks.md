# Catalog access and tasks

**Goal:** the plug-in changes the catalog safely, does not block Lightroom, and gives each error to the user.

## Tasks

1. Start each slow step in an async task. Network requests, catalog writes, and `LrTasks.sleep` can run only in a task.
2. Use `LrFunctionContext.callWithContext` or `postAsyncTaskWithContext`. Add a cleanup handler for each temporary file and each progress scope.
3. Use `LrTasks.pcall` in a task, not `pcall`. The standard `pcall` cannot yield in Lua 5.1.
4. Call `LrTasks.yield()` in long loops, so that Lightroom stays responsive.
5. Make property tables with `LrBinding.makePropertyTable(context)`, inside a function context. Give each `LrProgressScope` its `functionContext`.
6. Stop each background loop in the `LrShutdownPlugin` script. `LrDialogs` is not available in the `LrShutdownApp` script.

```lua
local LrDialogs = import("LrDialogs")
local LrFunctionContext = import("LrFunctionContext")

-- Run the update in a task. Show each error to the user.
LrFunctionContext.postAsyncTaskWithContext("ExampleUpdate", function(context)
    LrDialogs.attachErrorDialogToFunctionContext(context)
    update_selected_photos(context)
end)
```

## Catalog writes

1. Change the catalog only inside `catalog:withWriteAccessDo(actionName, func, timeoutParams)`. Lightroom shows the action name in the Undo menu.
2. Get the data and do the network and file work before the write block. Do only catalog changes inside the write block.
3. Give `timeoutParams`, such as `{ timeout = 10 }`. Without it, the call fails when another write block is open.
4. Check the result: `"executed"`, `"queued"`, or `"aborted"`. For `"aborted"`, tell the user that the change did not occur.
5. Use one write block for each user action. Do not open a write block for each photo.
6. Use `catalog:withPrivateWriteAccessDo` only for `photo:setPropertyForPlugin` and the other calls that the API reference permits. It has no action name and no Undo step.
7. The SDK has no batch write. A change to many photos is the only exception to rule 5. Write in parts, such as 100 photos, and call `LrTasks.yield()` between the parts. Each part is one Undo step. The part size is a suggestion, not an Adobe value.
8. For a very large change, `catalog:withProlongedWriteAccessDo` shows a warning and blocks the user interface. Use it only with the owner's approval.

## Read photo data

1. For many photos, use `catalog:batchGetRawMetadata` or `catalog:batchGetFormattedMetadata`, not one call for each photo.
2. Use `getRawMetadata` for values that the code uses, and `getFormattedMetadata` for text that the user sees.
3. Expect `nil` for each metadata value. A photo can have no date, no camera, or no title.
4. Lightroom dates count seconds from 1 January 2001, not from 1970. Convert them with `LrDate.timeToPosixDate`, or read the keys that end in `ISO8601`.

## Progress

1. Show an `LrProgressScope` for each task that takes longer than about 1 second.
2. Set the progress value as the work continues. Call `done()` in the cleanup handler.
3. Check `isCanceled()` in each loop. Stop, and leave the catalog in a correct state.

## Export services

1. `processRenderedPhotos` already runs in a task. Do not start another task in it.
2. In `processRenderedPhotos`, call `exportContext:configureProgress` first.
3. For each rendition, call `rendition:waitForRender()`, and check the result.
4. Call `rendition:uploadFailed(message)` for each photo that fails. Continue with the next photo.
5. Remove each temporary file after the upload, in success and in failure.

## Metadata providers

1. Never change the `id` of a metadata field after a release. Lightroom stores the values with the `id`.
2. Increase `schemaVersion` when the fields change. Move old values in `updateFromEarlierSchemaVersion`.
3. Remove a field only with the owner's approval. The user loses the values.
4. A field `dataType` can be only `string`, `enum`, or `url`. Store a number as a string.
5. A searchable string can have no more than 511 bytes.
6. Smart collections can search a plug-in field only as text or as an enum, never as a number.
7. The values stay in the catalog. Lightroom does not write them to XMP or to exported files. Tell the user.
8. When you change `searchable` or another property of a field, increase the `version` of that field. A new `schemaVersion` is not sufficient.

## Develop settings

1. Read and change develop settings with the documented APIs, such as `photo:getDevelopSettings` and `photo:applyDevelopSettings`.
2. Apply develop settings inside a write block. Give the action a clear name for the Undo menu.
3. Use `LrDevelopController` only when the Develop module is open.
4. Background AI can lock a photo. With SDK 15.3 or later, call `photo:isAvailableForEditing()` before you change develop settings. Skip each locked photo, and tell the user.

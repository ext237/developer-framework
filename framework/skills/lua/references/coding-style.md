# Lua coding style

**Goal:** each Lua file looks the same, and each reader knows which Lua version it targets.

The names in this file are suggestions. Record the project's own convention, and follow it.

## Formatting

1. Format with StyLua and the project's `stylua.toml`: 4 spaces, 120 characters for each line.
2. Set the StyLua `syntax` to the host version, such as `Lua51` or `LuaJIT`.
3. Use double quotes for strings. Use `[[ ]]` for long text.
4. Put a blank line and a comment before each major block.

## Names

1. Use `snake_case` for variables and functions, and `PascalCase` for a table that acts as a class.
2. Use `UPPER_CASE` for constants.
3. Use `_` for a value that the code does not use, such as `for _, item in ipairs(items)`.
4. Use the same name for a module file and the variable that holds the module: `local text_utils = require("text_utils")`.

## Modules

```lua
-- Functions for task titles.
local M = {}

-- Return the title with no spaces at the start or the end.
function M.clean_title(title)
    return (title:gsub("^%s+", ""):gsub("%s+$", ""))
end

return M
```

1. Put the `require` calls at the top of the file.
2. Keep private functions `local` in the file. Do not add them to the returned table.
3. Use a colon for methods (`object:method()`) and a dot for plain functions (`module.function()`).

## Version differences

| Feature | 5.1 and LuaJIT | 5.3, 5.4, and 5.5 |
| --- | --- | --- |
| Integer type | No. Each number is a float. | Yes, from 5.3. `//` is floor division. |
| `goto` and labels | 5.1: no. LuaJIT: yes. | Yes |
| `setfenv` and `getfenv` | Yes | No. Use the `env` argument of `load`. |
| `unpack` | Global `unpack` | `table.unpack` |
| `loadstring` | Yes | No. Use `load`. |
| Constants and to-be-closed variables | No | `<const>` and `<close>`, from 5.4 |
| `global` declarations | No | 5.5 only |

When the code must run on more than one version, test on each version.

The current luacheck and StyLua releases do not read Lua 5.5 `global` declarations. Do not use `global` declarations until both tools support them.

## Comments and types

1. Put a short comment above each function that says what the function returns.
2. Use LuaLS annotations, such as `---@param` and `---@return`, for the public functions of a module.

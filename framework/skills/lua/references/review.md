# Lua review checks

Run these with the checks in [security.md](security.md).

- The code uses only the features of the host's Lua version.
- Each variable and function is `local`. Each global is necessary, and the luacheck configuration declares it.
- Each module returns one table, and does not change other modules or the standard library.
- Expected failures return `nil` and a message. Programming errors call `error`.
- `pcall` or `xpcall` is at the edge of the program, and the error is shown or logged.
- `#` is used only on sequences.
- Long strings use `table.concat`, not `..` in a loop.
- Each new LuaRocks package has a dependency report, the owner's approval, and a pinned version.
- luacheck and StyLua pass. busted tests ran on the host's Lua version, and the results are recorded.

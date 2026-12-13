---
name: lua
description: Standards for Lua code - the Lua version of the host (5.1, LuaJIT, 5.4, 5.5), local variables, modules, errors, tables, strings, safe use of load and os.execute, luacheck, StyLua, LuaLS, and busted tests. Use when writing, changing, reviewing, or testing a .lua file, a Lua module, or a Lua plug-in or script for a host application, such as a Lightroom Classic plug-in.
license: MIT
metadata:
  author: "Joe Lippeatt"
  copyright: "Copyright (c) 2026 Joe Lippeatt"
  source: "https://github.com/ext237/developer-framework"
  notice: "Keep the license and copyright notice in each copy of this skill."
---

# Lua

**Goal:** Lua code that runs on the host's Lua version, has no global variables by accident, and passes luacheck and StyLua.

## Always apply

1. Record the host's Lua version. Use only features of that version. Lightroom Classic uses Lua 5.1. Neovim and OpenResty use LuaJIT. The current standalone Lua is 5.5.
2. Make each variable and function `local`. Use a global variable only when the host needs it, and declare the global in the luacheck configuration.
3. Write each module as a file that returns one table. Do not change other modules or the standard library tables.
4. Return `nil` and an error message for an expected failure, such as a missing file. Call `error` for a programming error.
5. Use `pcall` or `xpcall` at the edge of the program, such as a command or an event handler. Show or log the error there.
6. Use the `#` operator only on a sequence: a table with no `nil` values between index 1 and the end. Indexes start at 1.
7. Build long strings with `table.concat`, not with `..` in a loop.
8. Never run text from a user, a file, or a network with `load`, `loadstring`, or `dofile`.
9. Do not use `os.execute` or `io.popen` with text from a user or a file. When a command needs a value, quote the value and check the exit code.
10. Install packages with LuaRocks only after the dependency report from the `dependencies` skill and the owner's approval. Pin each version.

## Run on changed files before you hand back

| Changed file | Command |
| --- | --- |
| A `.lua` file | `luacheck <files>` |
| A `.lua` file | `stylua --check <files>` |
| A module with tests | `busted`, with the host's Lua version. Read [references/testing.md](references/testing.md). |

Report PASS, FAIL, or NOT RUN with a reason.

## Read more only when needed

| When the task involves | Read |
| --- | --- |
| Names, formatting, file layout, version differences | [references/coding-style.md](references/coding-style.md) |
| Input, `load`, commands, files, secrets | [references/security.md](references/security.md) |
| Writing or running tests | [references/testing.md](references/testing.md) |
| Reviewing Lua code | [references/review.md](references/review.md) and [references/security.md](references/security.md) |

## Tools and files

- [tools.json](tools.json): Lua, luacheck, StyLua, Lua Language Server, busted, and LuaRocks.
- [assets/.luacheckrc](assets/.luacheckrc) and [assets/stylua.toml](assets/stylua.toml): copy them to the project root. Set the host's Lua version in both files. Add each global that the host sets to `read_globals`, with a comment.

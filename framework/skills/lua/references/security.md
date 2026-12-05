# Lua security

**Goal:** Lua code never runs text from outside as code, and never gives that text to a shell.

## Code from text

1. Never call `load`, `loadstring`, `loadfile`, or `dofile` with outside text. Outside text comes from a user, a network, or a file that a user can change.
2. Read data files with a parser, such as a JSON library. Do not store data as Lua code and run it.
3. When the project must run a user script, such as a configuration script, get the owner's approval first. Then:
   - In Lua 5.2 and later, use `load(text, name, "t", env)`, with a new `env` table that has only the safe functions.
   - In Lua 5.1, use `setfenv` on the loaded function. Lightroom Classic has no `setfenv`, so a Lightroom plug-in cannot run user scripts.
   - Never load binary chunks from outside. In Lua 5.2 and later and in LuaJIT, use mode `"t"`. Lua 5.1 has no mode, so reject text that starts with the byte `"\27"`.
   - Tell the owner that a sandbox does not stop an endless loop or a large memory use.

## Commands and files

1. Avoid `os.execute` and `io.popen` when a Lua function or a host API does the task.
2. When a command is necessary, put each value in quotes, and escape the quotes in the value. Never put text from a user in a command.
3. Check the result of `os.execute`. In Lua 5.1 and LuaJIT, the result is the exit code. In Lua 5.2 and later, the results are `true` or `nil`, the type, and the code.
4. In Lua 5.1 and LuaJIT, `io.popen` does not give the exit code. Use `os.execute` when the exit code is necessary.
5. Check each path from a user before you open the file. Do not let the path leave the permitted folder.
6. Open files with `io.open`, check the returned error, and close each file.

## Secrets

1. Never put a password, token, or key in a Lua file.
2. Use the host's secret store when the host has one. Otherwise, read the secret from an environment variable.
3. Never write a secret to a log or an error message.

## Security review checks

- No `load`, `loadstring`, `loadfile`, or `dofile` with outside text, as rule 1 defines it.
- Each sandbox for user scripts has the owner's approval, an environment with only the safe functions, and no binary chunks.
- No `os.execute` or `io.popen` with text from a user. Each value in a command is quoted, and each result is checked.
- Each path from a user is checked before the file opens.
- No secret in the code, the logs, or the error messages.

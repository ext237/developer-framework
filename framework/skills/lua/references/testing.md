# Lua testing

**Goal:** each module has tests that run on the host's Lua version.

1. Write tests with busted. Put them in `spec/`, named `<module>_spec.lua`.
2. Run the tests with the host's Lua version. Homebrew's `lua` and `luarocks` use the newest Lua, which can be a different version.
   - Install busted for the host version, such as `luarocks --lua-version=5.1 install busted` for a Lua 5.1 host.
   - Run busted with the matching interpreter, such as `busted --lua=luajit` for a Lua 5.1 host.
3. Put the logic in modules that do not need the host application. Test those modules with busted.
4. Replace each host API with a test double in the tests. Do the manual steps in the host for the parts that use the host API.
5. Test `nil` values, empty tables, empty strings, non-ASCII text, and very large numbers.
6. Test each error return: check the `nil` and the error message.
7. Run luacheck and StyLua with the tests.
8. Record the interpreter and its version, the commands, the results, and the tested commit.

```lua
local text_utils = require("text_utils")

describe("clean_title", function()
    it("removes spaces at the start and the end", function()
        assert.are.equal("Order", text_utils.clean_title("  Order "))
    end)
end)
```

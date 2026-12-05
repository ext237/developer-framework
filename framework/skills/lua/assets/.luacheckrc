-- luacheck configuration. Copy this file to the project root.
-- Set std to the host's Lua version: lua51, luajit, lua53, or lua54.
-- Use the same version as syntax in stylua.toml.
std = "lua54"

-- Lines can have 120 characters, the same as stylua.toml.
max_line_length = 120

-- Globals that the host application sets. Add each host global here, with a comment.
-- Example for Lightroom Classic: read_globals = { "import", "LOC", "_PLUGIN", "WIN_ENV", "MAC_ENV" }
read_globals = {}


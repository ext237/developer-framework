# Shell coding style

The names and folders here are examples. Use the project's recorded convention when it has one.

## Formatting

1. Let shfmt format the script. The template uses four spaces: `shfmt -i 4 -ci -bn`.
2. Use `${name}` braces when text follows the variable: `"${name}_backup"`.
3. Keep lines under 100 characters. Break long commands after `|` or `&&`, or with `\`.

## Names

| Element | Form | Example |
| --- | --- | --- |
| Function, local variable | `snake_case` | `copy_backup` |
| Exported variable, constant | `UPPER_SNAKE_CASE` | `BACKUP_DIR` |
| Published command | lowercase kebab-case, no extension | `sync-orders` |
| Developer script | lowercase kebab-case, `.sh` | `check-release.sh` |
| Sourced library | lowercase kebab-case, `.sh` | `log-output.sh` |

Do not use uppercase names for ordinary variables. Uppercase names can collide with environment variables.

## File layout

```text
bin/      Published commands
scripts/  Developer and maintenance scripts
lib/      Functions that scripts source, when needed
tests/    Bats tests and synthetic fixtures
```

1. Give published commands the execute permission: `chmod +x`.
2. Keep state and logs in system folders, not in the repository. Follow the `cli` skill.

## Run the checks

```sh
shellcheck scripts/*.sh bin/*
shfmt -d -i 4 -ci -bn scripts/ bin/
bats tests/
```

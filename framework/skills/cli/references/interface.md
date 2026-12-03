# Command interface

## Options

1. Use long options with two dashes in kebab-case: `--include-archived`. Name a flag for what it turns on.
2. Give a short option, such as `-v`, only to a common option. Do not change it later.
3. Use `--help` and `-h` for help, and `--version` for the version.
4. Give each optional argument a default. Show it in the help.
5. Reject unknown options and conflicting options with a clear message.
6. Read settings in this order: options, then environment variables, then the configuration file, then defaults.
7. Name environment variables in `UPPER_SNAKE_CASE` with a product prefix: `ACME_API_URL`.
8. Keep options stable. When you must change one, keep the old name working for one release, with a warning.

## Help text

1. Start with one line that says what the command does.
2. Show the usage line, each option with its default, and one or two examples.
3. Write help for people and for agents: one command for each step, and the expected result.

## Output

1. Keep standard output for results. A person or another program reads it.
2. Give `--json` when another program uses the result. Keep its schema stable, and document it.
3. Do not mix progress messages, banners, or color into machine output.
4. Turn off color when the output is not a terminal, or when `NO_COLOR` is set.
5. Show progress for work longer than about 2 seconds, on standard error.
6. Make error messages say what failed and what to do: "Cannot read orders.csv: file not found. Check the --input path."

## Exit codes

| Code | Meaning |
| --- | --- |
| 0 | Success |
| 1 | The work failed |
| 2 | Wrong use: a bad option or a missing argument |
| Other | Documented failure types that callers need to tell apart |

Never exit with 0 after an error.

## Prompts

1. Prompt only when standard input is a terminal.
2. Give a flag for each answer, so scripts and agents can run the command without prompts.
3. Ask a specific question: "Delete 42 draft invoices? Type the number to confirm." Not "OK?".

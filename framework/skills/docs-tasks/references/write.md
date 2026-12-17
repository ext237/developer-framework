# Write one task

**Goal:** a developer or an agent who knows the language, but not this feature, starts to code after they read the task.

Copy [../assets/task-template.md](../assets/task-template.md) to `tasks/<task ID>-<description>.md`.

## Sections

| Section | Contents | Not enough |
| --- | --- | --- |
| Header | Status, feature link, covers, depends on, estimate | |
| **Goal** | What works after the task that did not work before. One or two sentences. | "Record field changes." |
| **Requirements** | The requirement text, copied from the feature spec, with each ID | "Core Services §11" |
| **Current state** | The files that exist now, with their paths, and what each does for this task | "Confirm the paths before coding." |
| **Changes** | Each file to create or change. For each: the class, function, route, table, or screen, with names and types. | "Implement the result in Purpose." |
| **Data and examples** | One example input and the exact output: rows, JSON, or screen text | No example |
| **Errors** | Each failure, and what the code does: the status code, the message, or the log line | "Handle errors." |
| **Acceptance tests** | 1 to 4 tests. Each has a name, a test file, and Given, When, Then with exact values. | "The events use stable field IDs." |
| **Not in this task** | Work that a reader can expect here, and the task that does it | "No duplicate history." |
| **Questions** | Each decision that blocks the task. "None." when there are none. During the build, the answered questions stay here. See [tiers.md](tiers.md). | Open questions in other sections |

## Rules

1. Say each thing in the names that the code uses. Put names, paths, and values in code spans.
2. Copy the requirement text. A developer must not open three other files to know what to build.
3. Read each path in **Current state** in the code. Mark each new file `(new)` in **Changes**.
4. Make the design decisions: names, types, data shapes, and error results. That is the purpose of the task.
    End each list item in **Changes** and **Errors** with its source tag: `[src: JAMES-004-R01, new]`.
    A source is a feature spec or QA ID, or a task ID. It can be a decision ID such as `JAMES-ADR-004`, or a design document ID such as `JAMES-004-DESIGN`. It can also be a file in the repository, or `new`.
    `new` means that you made the choice, with no source in the project. The design check in [ready.md](ready.md) reviews each `new` choice.
5. Use the names from the tasks that this task depends on. Read their code when they are Done.
6. Give each acceptance test exact values. "It works" and "is recorded" are not values.
7. Link each acceptance test to the QA case that it automates, when there is one.
8. Write each "do not" as a fact: "Do not call `Task::save()` events for history. `TaskService::update()` calls the recorder." Not: "Do not rely only on model events."
9. Do not copy project rules into the task. Test data, evidence, commit, and review rules go in `AGENTS.md` once.
10. Short sentences do not mean less information. Use more sentences, not fewer facts.
11. Give the expected result, not the steps to write the code. A task gives the result, the inputs and outputs, the limits, the acceptance tests, and the controls. The developer agent of each tier has its own process.
12. For a `t0` or `t1` task, also give the full signature of each function, and exact inputs with their outputs. In **Current state**, name one file in the project that the code can copy.

## Words that hide a missing fact

Each of these words means that the author did not write the fact. Replace the word with the fact.

| Word | Replace with |
| --- | --- |
| "applicable", "relevant", "appropriate" | The list of items, by name |
| "the approved contract", "the approved runner" | The file path and the section |
| "required", "necessary" (with no list) | The list |
| "safe", "ordinary", "proper" | The rule that makes it so: "fields with `audit: true` in `config/audit.php`" |
| "as needed", "if needed", "where needed" | The condition |
| "etc." | The closed list |
| "confirm before coding" | The fact. Find it now, or add a question. |

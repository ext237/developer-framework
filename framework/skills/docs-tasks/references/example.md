# Example: a failed task, and the same task rewritten

**Goal:** show the difference between a task that only looks complete and a task that a developer can code from.

## The failed task

An agent split a large specification into 1-hour tasks, and wrote this task. It is shortened here.

```markdown
## Purpose
Record approved ordinary field changes and lifecycle events.

## Scope and exclusions
No duplicate activity history or runtime diagnostics package selection.
Confirm exact implementation and test paths in the Issue before coding.

## Requirements and acceptance criteria
- AC01: The required field events use stable field IDs and trusted actor.
- AC02: The archive event exists without a duplicate status event.
- AC03: Required audit is retained for each applicable change.

## Procedure
1. Read the cited source sections and approved applicable contracts.
2. Implement only the result in Purpose.
3. Add direct automated tests for each acceptance criterion.
```

Each sentence passes the writing rules. A developer still cannot start:

| Gap | The developer must ask |
| --- | --- |
| "approved ordinary field changes" | Which fields? Which models? Where is the list? |
| "lifecycle events" | Which events? Only archive, or also create and delete? |
| "stable field IDs" | What is a field ID? A column name, or a key such as `task.title`? |
| "trusted actor" | Where does the actor come from: the session, a token, or a job? |
| "Required audit is retained" | Retained where? For how long? What does a row hold? |
| "Confirm exact paths before coding" | The author did not read the code. Each developer must do that work again. |
| "Read the cited source sections" | The requirement text is in other files. The task gives section numbers only. |
| No example | Nobody knows the expected output. QA cannot write a test. |

Half of the file was rules that each task repeated: test data, evidence, and "do not report a check as PASS". Those rules go in `AGENTS.md` once.

The cause was in the process, not in the writing:

1. The agent wrote dozens of tasks before any code existed. It did not know the names, so it wrote placeholders.
2. The agent did not read the code. "Confirm the paths" moved that work to the developer.
3. The feature spec had gaps, such as "ordinary fields". The agent copied each gap into the task.
4. The rules asked for IDs, links, and status lines. No rule asked for a field name, a value, or an example.

## The same task, rewritten

The project names and values here are examples.

~~~~markdown
# JAMES-004-T02: Record changes to task fields

Saves each change to a task's fields in the task history.

**Status:** Ready
**Feature:** [JAMES-004-FEATURE.md](../JAMES-004-FEATURE.md)
**Type:** feature
**Covers:** JAMES-004-R01, JAMES-004-R02
**Automates:** JAMES-004-Q01, JAMES-004-Q02
**Depends on:** JAMES-004-T01
**Estimate:** 50 min
**Tier:** t2. The task changes a service that other features call.
**Patterns:** None.
**Ready check:** Review agent, 2026-12-03.

## Goal

When a user changes the title, the due date, or the owner of a task, the system saves one history row for each changed field.

## Requirements

**JAMES-004-R01** When a user changes an audited field of a task, the system must save the field key, the old value, the new value, the user, and the time.

**JAMES-004-R02** The system must not save a history row when the new value is the same as the old value.

## Current state

- `app/Models/Task.php`: the task model. Columns `title`, `due_date`, `owner_id`, `status`.
- `app/Services/TaskService.php`: `update(Task $task, array $input, User $user): Task` saves the changes. Controllers call it. Imports and jobs also call it.
- `app/Models/FieldChange.php` and table `field_changes`: added by JAMES-004-T01. Columns `model_type`, `model_id`, `field_key`, `old_value`, `new_value`, `user_id`, `changed_at`.
- `config/audit.php`: added by JAMES-004-T01. Maps each audited column to a field key.

```php
'task' => ['title' => 'task.title', 'due_date' => 'task.due_date', 'owner_id' => 'task.owner'],
```

## Changes

- `app/Audit/FieldChangeRecorder.php` (new): add `record(Model $model, array $before, User $user): int`. Compare `$before` with `$model->getAttributes()` for the columns in `config('audit.task')`. Insert one `field_changes` row for each changed column. Return the number of rows. [src: JAMES-004-R01, JAMES-004-R02, new]
- `app/Services/TaskService.php`: in `update()`, read `$before = $task->getOriginal()` before the save. After the save, call `FieldChangeRecorder::record($task, $before, $user)`. Use one database transaction for the save and the history. [src: app/Services/TaskService.php, JAMES-004-R01]

Do not use Eloquent model events for history. Imports save with `saveQuietly()`, and model events do not run for them. `TaskService::update()` is the one place that saves task changes.

## Data and examples

User 12 changes task 7. The title changes from "Draft plan" to "Final plan". The due date changes from `2026-12-10` to `2026-12-15`. The status changes from `open` to `active`.

`field_changes` gets 2 rows. `status` is not in `config/audit.php`, so it gets no row.

| model_type | model_id | field_key | old_value | new_value | user_id |
| --- | --- | --- | --- | --- | --- |
| `task` | 7 | `task.title` | `Draft plan` | `Final plan` | 12 |
| `task` | 7 | `task.due_date` | `2026-12-10` | `2026-12-15` | 12 |

`changed_at` is the time of the save, in UTC.

## Errors

- When the history insert fails, the transaction rolls back. The task change is not saved. `TaskService::update()` throws the database exception, and the controller returns status `500`. [src: new]

## Controls

**Access:** None. This task adds no route. `TaskController::update()` checks `tasks.edit` before it calls `TaskService::update()`. [src: app/Http/Controllers/TaskController.php]
**Input:** None. The values come from `TaskService::update()`, which checks them before the save. [src: app/Services/TaskService.php]
**Output:** None. This task shows no value. JAMES-004-T04 shows the history.
**Data:** Do not write `old_value` or `new_value` to the log. When the insert fails, log the task ID and the field key only. [src: JAMES-004-R01]
**Limits:** One insert for each changed audited field. No other query. [src: new]

## Acceptance tests

**Test file:** `tests/Feature/Audit/FieldChangeRecorderTest.php`
**Run:** `php artisan test --filter=FieldChangeRecorderTest`

1. `test_saves_one_row_for_each_changed_audited_field` (JAMES-004-Q01)
    - Kind: example
    - Given: task 7 with title "Draft plan", due date `2026-12-10`, status `open`. User 12.
    - When: `TaskService::update()` with title "Final plan", due date `2026-12-15`, status `active`, by user 12.
    - Then: `field_changes` has 2 rows for task 7, with the values in the table above. No row has the key `task.status`.
2. `test_saves_no_row_when_the_value_is_the_same` (JAMES-004-Q02)
    - Kind: example
    - Given: task 7 with title "Draft plan".
    - When: `TaskService::update()` with title "Draft plan".
    - Then: `field_changes` has 0 rows for task 7.
3. `test_rolls_back_the_task_change_when_history_fails`
    - Kind: example
    - Given: task 7 with title "Draft plan". The `field_changes` table is dropped in the test.
    - When: `TaskService::update()` with title "Final plan".
    - Then: an exception is thrown, and task 7 still has the title "Draft plan".
4. `test_row_count_equals_changed_audited_fields`
    - Kind: property
    - Given: task 7, and any new values for `title`, `due_date`, `owner_id`, and `status`.
    - When: `TaskService::update()` with those values.
    - Then: always true: the number of new `field_changes` rows equals the number of audited columns whose value changed. The log has no `old_value` or `new_value` text.

## Keep working

- `tests/Feature/TaskUpdateTest.php`: all tests pass, with no change to the file.
- `TaskService::update(Task $task, array $input, User $user): Task` keeps its signature. Controllers, imports, and jobs call it.

## Not in this task

- The archive event: JAMES-004-T03.
- The screen that shows the history: JAMES-004-T04.
- History for projects and comments: JAMES-004-T05.

## Questions

None.
~~~~

## What changed

1. The goal says which fields, and what the user sees.
2. The requirement text is in the task.
3. The author read the code. Each path is real, and each name comes from the code.
4. The author made the design decisions: the class, the function, the transaction, and why not model events.
5. The example and the tests use the same values. QA uses them to write the QA case.
6. The project rules are not in the task. They are in `AGENTS.md`.
7. The task is longer, but each line is a fact that a developer uses.
8. Each control is a fact with a reason, or "None." with the reason. The row count and the **Data** control must always be true, so the author added a property test. The task is `t2` and has no `S` ID, so example tests can also be enough.
9. The author wrote the test file with the task. The **Run:** line runs only these tests. The developer does not change them.

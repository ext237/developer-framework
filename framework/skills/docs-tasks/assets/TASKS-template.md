# PROJ-000-TASKS: Feature name

[One sentence: the task map for the feature, in build order.]

**Status:** Draft
**Approved by:** Not approved.
**Feature:** [PROJ-000-FEATURE.md](PROJ-000-FEATURE.md)

Replace `PROJ-000` with the feature ID. Save the copy as `PROJ-000-TASKS.md` in the feature folder. Delete this line.

## Project facts

- Source folders: `app/`, `resources/`.
- Test command: `php artisan test`.
- Test folder: `tests/Feature/`.

## Tasks

| Task | Slice | Title | Result | Covers | Depends on | Estimate | Tier | Status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| PROJ-000-T01 | 1 | Short title | `GET /items/7` returns the item with `name` and `price`. | PROJ-000-R01 | None | 45 min | t2 | Draft |
| PROJ-000-T02 | 2 | Short title | A second result that a test can show. | PROJ-000-R02 | PROJ-000-T01 | 60 min | t3 | Draft |

The **Slice** is the number of the slice in the feature spec's **Slices** list. Put the tasks in slice order. The first task of each slice is the thinnest path of that slice that works from end to end.
The **Tier** is the model tier, `t0` to `t4`. The `docs-tasks` skill's `references/tiers.md` has the rules.

## Not in this feature

- Work that a reader can expect, but that this feature does not include.

## Changes

| Date | Change | Reason |
| --- | --- | --- |
| YYYY-MM-DD | First version. | New feature. |

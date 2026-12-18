# Incident resolution

**Goal:** stop the harm first, fix the cause second, and make sure it does not happen again.

## Urgency

Use the project's urgency levels. When the project has none, use these:

| Level | When | First action |
| --- | --- | --- |
| Critical | Possible security or data problem, data loss, or the service is down for all users | Tell the owner at once. Stop other incident work. |
| High | A main task fails, and there is no other way to do it | Tell the owner the same day. |
| Normal | A task fails, and users have another way to do it | Add it to the normal work list. |

## Stop the harm

The owner, or the operational owner that the owner names, approves each production action.
Recommend the smallest safe action first:

1. Roll back to the last good release.
2. Turn off the feature that fails.
3. Limit the traffic or the users that reach the feature.

Do not change the application code in production. A fix goes through the normal change, review, and release steps.

## Find and fix the cause

1. Reproduce the problem in an isolated environment with sample data.
2. Record each confirmed defect, and link it to the incident record.
3. Link each defect to the feature ID that it affects.
4. Fix and review the defect with the `code-review` skill.
5. When the incident had a security or data impact, test the fix with the `security-review` skill.
6. Make sure that a test fails without the fix. The author of the `bugfix` task writes it. The agent that fixes the code does not write it. Use the testing reference of the technology skill.

## Close the incident

1. Check in production that the function works again. Use authorized observation, such as monitors or a check by the owner.
2. Record the cause, the impact, the fix, the release, and who checked it.
3. Record the work that stops the problem from coming back: tests, monitors, or requirements. Link each item.
4. List each risk that is still open, with its owner.
5. The owner closes the record. The investigator does not close their own incident.

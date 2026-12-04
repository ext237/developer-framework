# Finding the cause

**Goal:** find the first place where the code or the data goes wrong, with evidence.

## Steps

1. Write down the expected result and the actual result. Use the requirement when there is one.
2. Reproduce the defect with a test, or with exact steps. Record the commit and the environment.
3. Start at the failure. Find the wrong value or state there.
4. Go back one step: the caller, the function that made the value, or the data that it read.
5. At each step, compare the actual value with the expected value. Use a debugger, a log line, or a test.
6. Continue back until you find a step where the input is correct and the output is wrong. That step is the cause.
7. Record the path: each step, what you expected, and what you found.
8. Fix the cause. Run the failing test. It must pass now.
9. Run the tests of the code near the cause, and of each caller that you changed.
10. Remove the log lines and the debug code that you added.

When the cause is in stored data, fix the code that wrote it. Then fix the data with a reviewed migration or script.

## Common symptom patches

Each of these stops the error message but leaves the defect. Use them only when the contract allows the case, as rule 5 in `SKILL.md` says.

| Symptom patch | Ask instead |
| --- | --- |
| `if (value != null)` around the code that failed | Why is the value null? Which step must set it? |
| `value ?? 0` or `value \|\| ""` | Is 0 or an empty string a correct value here, or does it hide missing data? |
| A `try` with an empty `catch` | What throws, and why? Who must know about the failure? |
| A retry loop around a call that fails | Why does the call fail? Is the input wrong, or the service? |
| A `sleep` or a delay before a step | Which step finishes late, and what must the code wait for? |
| A special case for one record ID or one user | What makes that record different? Do other records have it too? |
| A type cast or `as any` to stop a type error | Which value has the wrong type, and where did it get it? |
| A test expectation changed to match the wrong output | Is the requirement wrong, or the code? Ask the owner when the requirement is not clear. |
| A second copy of the code that works for the failing case | Why does the first copy fail? Fix it, and keep one copy. |

## Guards that are correct

A guard is correct when the design allows the case:

- The type or the schema marks the value as optional.
- The requirement says what happens when the value is missing.
- The value comes from outside the system: user input, a file, or an external API. Validate it where it enters, and reject a value that is not valid with a clear error.

Inside the system, after the input is validated, do not check the same value again. Trust the validation, or fix it.

## Temporary guards

Sometimes the cause is outside your scope, and users need the product to work now.

1. Ask the owner before you add a temporary guard.
2. Put the defect ID in a comment on the guard: `// Temporary guard for JAMES-DEF-007. Remove when the import is fixed.`
3. Log each time the guard runs, so the problem stays visible.
4. Keep the defect record open. The guard is not the fix.
5. Record the guard, its owner, and its removal condition in the defect record.

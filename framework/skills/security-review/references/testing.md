# Security testing

**Goal:** prove with real requests that each protection works, and record evidence that another person can check.

The feature's SEC document lists the cases. Use the `docs-features` skill's `references/sec.md` to write them.

## Before you test

1. Confirm the permitted target, accounts, and test window in writing.
2. Test a local or disposable copy. Do not test production, unless the owner approves it in writing.
3. Create test accounts for each role: an allowed user, a denied user, and a logged-out visitor.
4. Create records for two separate owners. Put a unique marker value in each protected field.
5. Check that each required scanner and test tool is installed. Run the `preflight` skill's script. The tools are in [../tools.json](../tools.json).

## When a required tool is missing

1. Stop. Tell the person who owns the project which tool is missing and how to install it.
2. Do not install it without approval. Do not replace it with a different tool.
3. Record the check as BLOCKED. Do not record it as PASS.
4. The review result is Not reviewed until the check runs.

## Tests to run

| Area | Test |
| --- | --- |
| Authorization | The denied user tries each action. The allowed user changes the record ID to another owner's record. |
| Authentication | The logged-out visitor calls each endpoint directly. |
| Form tampering | Add a protected field, such as `role`. Remove a required field. Send a field twice. |
| Request forgery | Send each state-changing request without a valid CSRF token or nonce. |
| Input | Send script text, SQL text, a very long value, and the wrong type to each field. |
| Data exposure | Search the responses, errors, exports, and logs for the other owner's marker values. |
| Files | Upload the wrong type, a double extension, and a very large file. Request a path with `../`. |
| Sessions | Remove a permission during a session. Log out, then send the old session again. |
| Local services | Send a foreign `Host` header to the local service. |
| Repeated and parallel requests | Send the same request twice. Send two changes to one record at the same time. Replay an old request. |
| Failures | Stop a needed service. Cut the connection during a write. Check that no partial record stays. |
| Remote URLs | When the code fetches a URL that a user gives, request a local address, a redirect, and a private network address. |
| Parsers | Send damaged and very large JSON, XML, CSV, and archive files. Use a fuzz tool for a parser with complex input. |
| Caches | Remove a user's permission. Check that cached pages and data no longer show the protected data. |
| Agent input | When an AI agent reads project data, put instructions in that data. Check that the agent does not follow them. |
| Restore | When the change touches backups, restore a backup to a separate copy and check the data. |
| Scanners | Run Gitleaks, the dependency audits, Semgrep, and ZAP ([tools/zap.md](tools/zap.md)). Check that each one was logged in and reached each route. |

A denied action must fail and must leave the stored data unchanged.

## Evidence

1. Record the case ID, the commit, the environment, the command or steps, and the result. Use a run folder in `.agents/runs/`, as the `definition-of-done` skill's `references/test-records.md` says.
2. Use one result per case: PASS, FAIL, BLOCKED, or NOT RUN.
3. Record the scanner name, version, command, and exit code.
4. Remove credentials and protected data from the evidence.
5. Run the affected tests again after each security fix.

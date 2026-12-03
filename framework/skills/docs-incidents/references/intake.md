# Incident intake

**Goal:** one complete record, from the fewest questions to the reporter.

## Steps

1. Read the report. Find the evidence that you can already get: logs, error IDs, monitors, and recent releases.
2. Make a list of the facts that are still missing.
3. Ask the reporter only for the missing facts. Ask all the questions in one message.
4. Write the record with the template. Give it the next incident number.
5. Set the urgency. See [resolution.md](resolution.md).
6. Give the record to the owner, with the investigation that you recommend.

## Facts to collect

| Fact | Example |
| --- | --- |
| Release and environment | Version 2.3.1, production, EU server |
| Time, with the time zone | 2026-12-03 09:40 UTC |
| What the user did | Selected "Export" on the tenants page |
| Expected result | A CSV file downloads |
| Actual result | The page stops after 30 seconds. Error ID `a81f-22c0` |
| How often | Each time, for tenants with more than 5,000 records |
| Who is affected | All administrators of large tenants |
| Last time it worked | Before the 2.3.0 release |
| Can users continue | Yes, with a filter that exports fewer records |
| Possible security or data impact | None known |

## Questions not to ask

- Do not ask for a password, a token, or a session cookie.
- Do not ask for a screenshot that shows personal data. Ask for the error ID instead.
- Do not ask the reporter to try the action again when it can change or delete data.

## Evidence

1. Write the error ID, the log time, or the request ID in the record. Do not copy full logs into the repository.
2. Remove names, email addresses, account numbers, and secrets from each quote.
3. Put full evidence in the restricted location that the owner chose. Link to it from the record.

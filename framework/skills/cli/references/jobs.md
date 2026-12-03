# Scheduled and background jobs

1. Give each job a stable name and an ID for each run. Put the run ID in each log line.
2. Set a timeout, a retry limit, and a growing wait between retries.
3. Retry only work that is safe to repeat. Use an idempotency key for work that creates records or sends messages.
4. Limit each run: a batch size, a time limit, or both.
5. Prevent two runs at once when they share data. Use a lock file, a database lock, or the scheduler's setting.
6. Release the lock when the job stops, also after an error or a signal. Handle `SIGINT` and `SIGTERM`.
7. Save progress at safe points, so the next run can resume.
8. Check credentials and permissions when the job starts. Access can change after the job was scheduled.
9. Report each failure where a person sees it: an alert, a status file, or the scheduler's failure email.
10. After a recovery, check the stored data. Do not assume the recovery worked.
11. Do not poll in a tight loop. Wait between checks, or use an event.

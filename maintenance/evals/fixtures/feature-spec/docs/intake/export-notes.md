# Notes: CSV export

- The team lead exports the tasks of the team for the monthly report. Some people say "manager". It is the same person.
- The file has the columns title, owner, and status. The first row has the column names.
- When the team has no tasks, the file has only the row with the column names.
- A title can look like a formula. Example: `=SUM(A1)` must be `'=SUM(A1)` in the file.
- Export the file, or show an error: "The export did not finish. Try again."
- An idea from the developer for later: `title VARCHAR(200)`, and an index on `owner`.

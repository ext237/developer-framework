# Repository document review checks

Run the checker first. Then check each item that the checker cannot check.
Report each finding with the file, the heading, and the fix.

## Checker

- `check_repo_docs.py` ran with the project's `--expect` list and `--since` the base branch. It reported no failures. Each warning is fixed or explained.

## By hand

- The project has each document that the table in `SKILL.md` requires for it.
- Each command in the README getting-started steps and in `INSTALL.md` works as written. Someone ran the changed steps in a clean environment, and recorded the result.
- Versions, setting names, and paths match the code and the configuration.
- No document contains a real secret, a private address, or real user data.
- Each fact is in one document. The other documents link to it.
- The changelog has an entry for each user-visible change in the pull request.
- The commit updated each document that the `Before each commit` table in `SKILL.md` names for the change.
- Each README badge comes from a service. No badge has a typed version or status.
- Breaking changes are marked, with the steps to update.
- The license is the owner's choice. Third-party code keeps its notices.
- `THIRD_PARTY_NOTICES.md` matches the packages in the release file.
- `SECURITY.md` gives a contact that the owner chose.
- The user guide covers each changed task, with the names that the interface shows.
- The writing follows the `asd-ste100` skill.

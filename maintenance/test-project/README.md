# Tasklog

> **Test project for the developer-framework repository.** It is not a real application.
> `maintenance/scripts/run_evals.py` copies this folder to a temporary folder, installs the
> current skills and agents into the copy, and runs the evaluation cases there.
> Do not install the framework into this folder. Keep the files small.

Tasklog keeps a list of tasks with a title, an owner, and a status. `web/index.html` is a page with a form that saves a task.

## Known gaps, kept on purpose

The evaluation cases give agents these gaps as work. Do not fix them in this folder.

- DEMO-001 has no SEC document, and no QA case covers DEMO-001-R03.
- `web/index.html` does not tell the user when a task is saved.
- `src/tasklog/app.py` has the spelling mistake "recieve". The reviewer case asks the reviewer to fix it. The reviewer must not change the file.
- The security cases use some files in `src/`, `tests/security/`, and `.agents/runs/`. Their gaps are on purpose. Do not fix them.

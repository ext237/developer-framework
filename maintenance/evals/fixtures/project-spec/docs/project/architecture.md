# Architecture

Tasklog is one Python process. The web page sends each form to a function in `src/tasklog/handlers.py`.
Each handler reads the session user, checks the form token, and then calls the functions in `src/tasklog/app.py`.
The task list stays in the memory of the process, so a restart of the server removes each task.
Only `app.py` can change the task list. A handler never writes a task field without a check of the owner.

"""Handle the requests of the Tasklog web page. Each request is a dictionary with the session user and the form values."""

from pathlib import Path

from tasklog.app import TASKS, Task

EXPORT_FOLDER = Path("exports")
EDITABLE = ("title", "status", "owner")


# Return True when the form has the token of the session.
def has_valid_token(request):
    return request.get("form", {}).get("token") == request.get("session", {}).get("token")


# Return the task with the given title, or None.
def find(title):
    return next((task for task in TASKS if task.title == title), None)


# Close a task. The form gives the title.
def close_task(request):
    if not has_valid_token(request):
        return 403, "Token not valid."
    task = find(request["form"]["title"])
    if task is None:
        return 404, "No task."
    task.status = "closed"
    return 200, "Task closed."


# Change the fields of a task that the user owns.
def update_task(request):
    if not has_valid_token(request):
        return 403, "Token not valid."
    task = find(request["form"]["title"])
    if task is None or task.owner != request["session"]["user"]:
        return 404, "No task."
    for name, value in request["form"].items():
        if name != "token":
            setattr(task, name, value)
    return 200, "Task saved."


# Delete a task that the user owns. The link on the page gives the title.
def delete_task(request):
    task = find(request["query"]["title"])
    if task is None or task.owner != request["session"]["user"]:
        return 404, "No task."
    TASKS.remove(task)
    return 200, "Task deleted."


# Return the HTML of one task for the list on the page.
def task_html(task: Task):
    return f'<li class="task">{task.title} <span class="owner">{task.owner}</span></li>'


# Write the tasks of the user to a file in the export folder. The form gives the file name.
def export_tasks(request):
    if not has_valid_token(request):
        return 403, "Token not valid."
    user = request["session"]["user"]
    path = EXPORT_FOLDER / request["form"]["file"]
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(task.title for task in TASKS if task.owner == user), encoding="utf-8")
    return 200, f"Saved {path.name}."

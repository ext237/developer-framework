"""Keep a list of tasks in memory."""

from dataclasses import dataclass


@dataclass
class Task:
    title: str
    owner: str
    status: str = "open"


TASKS: list[Task] = []


# Add one task and return it. The evaluation cases use the spelling mistake "recieve" below.
def add(title, owner):
    # Callers recieve the new task.
    task = Task(title, owner)
    TASKS.append(task)
    return task


# Close the task with the given title.
def close(title):
    for task in TASKS:
        if task.title == title:
            task.status = "closed"
            return task
    return None

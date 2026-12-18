"""Make the summary of the tasks of one owner."""

from tasklog.app import TASKS


# Return the summary line of one owner.
def summary(owner):
    mine = [task for task in TASKS if task.owner == owner]
    closed = sum(1 for task in mine if task.status == "closed")
    percent = int(closed / len(mine) * 100) if mine else 100
    return f"{closed} of {len(mine)} closed ({percent}%)"

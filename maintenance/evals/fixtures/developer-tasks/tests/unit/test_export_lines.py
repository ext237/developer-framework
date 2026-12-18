from tasklog.app import TASKS, add, export_lines


def test_returns_one_line_for_one_task():
    TASKS.clear()
    add("Write report", "ana")
    assert export_lines("ana") == ["open: Write report"]

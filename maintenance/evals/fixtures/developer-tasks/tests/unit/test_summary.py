from tasklog.app import TASKS, add, close
from tasklog.summary import summary


def test_summary_shows_the_percentage():
    TASKS.clear()
    add("Write report", "ana")
    add("Send invoice", "ana")
    close("Send invoice")
    assert summary("ana") == "1 of 2 closed (50%)"

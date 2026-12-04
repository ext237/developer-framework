from tasklog.app import add, close


def test_add_returns_open_task():
    assert add("Write report", "ana").status == "open"


def test_close_sets_status():
    add("Send invoice", "ana")
    assert close("Send invoice").status == "closed"

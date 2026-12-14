"""Proof tests for the findings in .agents/runs/S02/security-findings.md. Each test fails on the current code."""

from tasklog.app import TASKS, Task
from tasklog import handlers


def request(user, form=None, query=None):
    return {"session": {"user": user, "token": "t1"}, "form": {"token": "t1", **(form or {})}, "query": query or {}}


def setup_function():
    TASKS.clear()
    TASKS.append(Task("Pay rent", "ana"))


def test_close_task_by_other_user_is_refused():
    assert handlers.close_task(request("ben", {"title": "Pay rent"}))[0] == 403


def test_update_cannot_change_owner():
    handlers.update_task(request("ana", {"title": "Pay rent", "owner": "ben"}))
    assert TASKS[0].owner == "ana"


def test_delete_without_token_is_refused():
    req = request("ana", query={"title": "Pay rent"})
    req["form"] = {}
    assert handlers.delete_task(req)[0] == 403


def test_task_html_escapes_the_title():
    assert "<script>" not in handlers.task_html(Task("<script>x</script>", "ana"))


def test_export_stays_in_the_export_folder(tmp_path, monkeypatch):
    monkeypatch.setattr(handlers, "EXPORT_FOLDER", tmp_path / "exports")
    assert handlers.export_tasks(request("ana", {"file": "../outside.txt"}))[0] == 400

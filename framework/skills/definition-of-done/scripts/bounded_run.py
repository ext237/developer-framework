#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Joe Lippeatt
# SPDX-License-Identifier: MIT

"""Run one command with a time limit, stop its process group, and report cleanup gaps."""

from __future__ import annotations

import os
from pathlib import Path
import signal
import subprocess
import tempfile

MAX_SECONDS = 900
TARGET_SECONDS = 300


def stop_tree(process: subprocess.Popen) -> str:
    """Stop only the process group created for this run. Return a cleanup error, if any."""
    if os.name == "nt":
        try:
            result = subprocess.run(["taskkill", "/PID", str(process.pid), "/T", "/F"],
                                    capture_output=True, text=True, timeout=10, check=False)
            if result.returncode:
                if process.poll() is None:
                    process.kill()
                return "taskkill could not stop the process tree; check for remaining children"
        except (OSError, subprocess.TimeoutExpired):
            if process.poll() is None:
                process.kill()
            return "taskkill was unavailable or timed out; check for remaining children"
    else:
        try:
            os.killpg(process.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
        except OSError as error:
            if process.poll() is None:
                process.kill()
            return f"process-group cleanup failed: {error}; check for remaining children"
    return ""


def run_bounded(command: list[str], root: Path, timeout: float = MAX_SECONDS,
                env: dict[str, str] | None = None) -> subprocess.CompletedProcess:
    """Capture output to files so a child cannot keep the runner's pipes open."""
    if timeout <= 0 or timeout > MAX_SECONDS:
        raise ValueError("timeout must be greater than zero and at most 900 seconds")
    options = {"creationflags": subprocess.CREATE_NEW_PROCESS_GROUP} if os.name == "nt" else {"start_new_session": True}
    with tempfile.TemporaryFile(mode="w+t", encoding="utf-8", errors="replace") as output, \
            tempfile.TemporaryFile(mode="w+t", encoding="utf-8", errors="replace") as error:
        process = subprocess.Popen(command, cwd=root, env=env, stdout=output, stderr=error, **options)
        timed_out = False
        cleanup = ""
        try:
            process.wait(timeout=timeout)
            if os.name != "nt":
                cleanup = stop_tree(process)
        except subprocess.TimeoutExpired:
            timed_out = True
            cleanup = stop_tree(process)
            try:
                process.wait(timeout=10)
            except subprocess.TimeoutExpired:
                process.kill()
                cleanup = " ".join((cleanup, "the parent did not exit; check for remaining children")).strip()
        except BaseException:
            stop_tree(process)
            try:
                process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                pass
            raise
        output.seek(0)
        error.seek(0)
        stdout, stderr = output.read(), error.read()
        if timed_out:
            stderr += f"\nTIMEOUT: stopped after {timeout:g} seconds. {cleanup}".rstrip()
            return subprocess.CompletedProcess(command, 1, stdout, stderr)
        if cleanup:
            return subprocess.CompletedProcess(command, 1, stdout, stderr + "\n" + cleanup)
        return subprocess.CompletedProcess(command, process.returncode, stdout, stderr)

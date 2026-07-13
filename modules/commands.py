"""
commands.py

Execute Linux commands and return structured results.

This module provides the only interface between drone-doc
and the underlying operating system.

Called by:
    modules.collector

Responsibilities:
    - Execute Linux commands
    - Capture stdout
    - Capture stderr
    - Capture exit status
    - Never raise an exception for normal command failures
"""
from __future__ import annotations

import subprocess


def run_command(command: list[str]) -> dict:
    """
    Execute a Linux command.

    Parameters
    ----------
    command
        Command and arguments.

    Returns
    -------
    dict
        Structured command result.
    """

    try:
        completed = subprocess.run(
            command,
            capture_output=True,
            text=True,
            check=False,
        )

        return {
            "command": " ".join(command),
            "success": completed.returncode == 0,
            "return_code": completed.returncode,
            "stdout": completed.stdout.strip(),
            "stderr": completed.stderr.strip(),
        }

    except Exception as exc:
        return {
            "command": " ".join(command),
            "success": False,
            "return_code": None,
            "stdout": "",
            "stderr": str(exc),
        }
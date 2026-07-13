"""
collector.py

Collect Linux system information.

This module defines which Linux commands should be executed
and organizes their results into a single Python dictionary.

Called by:
    main.py

Uses:
    modules.commands.run_command
"""

from __future__ import annotations

from modules.commands import run_command

SYSTEM_COMMANDS: dict[str, list[str]] = {
    "hostname": ["hostnamectl"],
    "kernel": ["uname", "-a"],
    "distribution": ["lsb_release", "-a"],
    "cpu": ["lscpu"],
}


def collect_system_info() -> dict[str, dict]:
    """
    Collect system information.

    Returns
    -------
    dict
        A dictionary containing the results of each command.
    """

    results: dict[str, dict] = {}

    for section, command in SYSTEM_COMMANDS.items():
        results[section] = run_command(command)

    return results
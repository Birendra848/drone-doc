"""
Basic import tests for drone-doc.
"""

from modules.collector import collect_system_info
from modules.commands import run_command
from modules.reports import (
    write_json_report,
    write_markdown_report,
)


def test_imports() -> None:
    """
    Verify that the project's public modules can be imported.
    """
    assert callable(run_command)
    assert callable(collect_system_info)
    assert callable(write_json_report)
    assert callable(write_markdown_report)
"""
reports.py

Generate report files from collected system information.

This module converts the Python data returned by the collector
into different output formats.

Called by:
    main.py

Uses:
    pathlib
    json
"""

from __future__ import annotations

import json
from pathlib import Path

REPORTS_DIR = Path("reports")


def write_json_report(data: dict) -> None:
    """
    Write the collected data to a JSON report.
    """

    output_file = REPORTS_DIR / "system_report.json"

    with output_file.open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


def write_markdown_report(data: dict) -> None:
    """
    Write the collected data to a Markdown report.
    """

    output_file = REPORTS_DIR / "system_report.md"

    with output_file.open("w", encoding="utf-8") as file:

        file.write("# Linux System Report\n\n")

        for section, result in data.items():

            file.write(f"## {section}\n\n")

            file.write(f"**Command:** `{result['command']}`\n\n")

            file.write(f"**Success:** {result['success']}\n\n")

            file.write(f"**Return Code:** {result['return_code']}\n\n")

            if result["stdout"]:
                file.write("### Standard Output\n\n")
                file.write("```text\n")
                file.write(result["stdout"])
                file.write("\n```\n\n")

            if result["stderr"]:
                file.write("### Standard Error\n\n")
                file.write("```text\n")
                file.write(result["stderr"])
                file.write("\n```\n\n")
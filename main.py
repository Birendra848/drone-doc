"""
main.py

Entry point for drone-doc.

This module coordinates the application's workflow:

1. Collect system information.
2. Generate reports.
3. Exit.

It intentionally contains very little logic.
"""

from modules.collector import collect_system_info
from modules.reports import (
    write_json_report,
    write_markdown_report,
)


def main() -> None:
    """
    Run the drone-doc application.
    """

    system_info = collect_system_info()

    write_json_report(system_info)
    write_markdown_report(system_info)

    print("System reports generated successfully.")
    print("Reports saved in: reports/")


if __name__ == "__main__":
    main()
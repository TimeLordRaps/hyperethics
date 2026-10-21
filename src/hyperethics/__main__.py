"""Run the five-layer status report or a named governance-profile operation.

    python -m hyperethics                   the five-layer status report
    python -m hyperethics governance-report the governance profile report
    python -m hyperethics check FILE.json   assess one governance system
"""

from __future__ import annotations

import sys

from .interchange import main as check_main
from .governance_report import main as governance_report_main
from .report import main as report_main


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if args and args[0] == "check":
        return check_main(args[1:])
    if args == ["governance-report"]:
        return governance_report_main()
    return report_main()


if __name__ == "__main__":
    sys.exit(main())

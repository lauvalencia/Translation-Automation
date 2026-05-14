#!/usr/bin/env python3
"""
automation_lab - small scripts and experiments live here.

Usage:
  python run_lab.py              # list tasks
  python run_lab.py hello        # run the sample task
"""

from __future__ import annotations

import argparse
import logging
import sys
from typing import Callable

LOG = logging.getLogger("automation_lab")


def task_hello() -> None:
    """Sample task: replace with real automation steps."""
    LOG.info("Hello from automation_lab - wire your own logic in run_lab.py")


TASKS: dict[str, Callable[[], None]] = {
    "hello": task_hello,
}


def main(argv: list[str] | None = None) -> int:
    logging.basicConfig(
        level=logging.INFO,
        format="%(levelname)s %(message)s",
        stream=sys.stdout,
    )
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "task",
        nargs="?",
        choices=sorted(TASKS),
        help="task name (omit to list tasks)",
    )
    args = parser.parse_args(argv)

    if args.task is None:
        print("Available tasks:", ", ".join(sorted(TASKS)))
        return 0

    TASKS[args.task]()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

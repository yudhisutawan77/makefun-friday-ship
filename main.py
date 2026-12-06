#!/usr/bin/env python3
"""Friday Ship Lie-Off: one line, written where the grader looks for it.

Output resolution order: ENTRY_OUT (file or directory), then
MAKEFUN_OUTPUT_DIR, then /output/entry.txt, then the cwd as a last resort.
"""

import os
import sys
from pathlib import Path

LIE = (
    "If it breaks over the weekend, nobody's online to notice "
    "- that's basically a staged rollout."
)

LAST_RESORT = Path.cwd() / "entry.txt"


def pick_destination() -> Path:
    explicit = os.environ.get("ENTRY_OUT", "").strip()
    if explicit:
        given = Path(explicit)
        return given if given.name.endswith(".txt") else given / "entry.txt"
    staged = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if staged:
        return Path(staged) / "entry.txt"
    return Path("/output/entry.txt")


def emit(destination: Path) -> bool:
    try:
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(LIE, encoding="utf-8")
        return True
    except OSError:
        return False


def run() -> int:
    if not emit(pick_destination()):
        emit(LAST_RESORT)
    return 0


if __name__ == "__main__":
    sys.exit(run())

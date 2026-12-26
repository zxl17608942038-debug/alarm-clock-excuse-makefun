#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Alarm Clock Gave for Not Waking You - one-liner for the make.fun bounty.

Alarm clock voice: hit snooze on itself, you looked peaceful, union rules.
"""
import os
from pathlib import Path

LINE = 'I snoozed myself first: you looked peaceful, I looked exhausted, and one of us had to respect the union contract.'
LIMIT = 160


def emit() -> str:
    assert 1 <= len(LINE) <= LIMIT, len(LINE)
    assert "\n" not in LINE
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    return LINE


if __name__ == "__main__":
    print(emit())

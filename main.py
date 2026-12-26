#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Alarm Clock Gave for Not Waking You - one-liner for the make.fun bounty.

Alarm clock voice: your snoring was a lullaby, I fell asleep on duty, overtime denied.
"""
import os
from pathlib import Path

LINE = "I didn't wake you because your snoring sounded like a lullaby and I fell asleep on duty — overtime denied."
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

#!/usr/bin/env python3
"""Houseplant Review — a one-line review, written by the plant.

Entry for make.fun's "Your Houseplant's One-Line Review of You" bounty.
It writes the plant's verdict on its owner to /output/entry.txt.

The review must be a single line of 1-199 characters (competition rule),
so the program refuses to write anything outside that range.
"""

from pathlib import Path

LINE = "Forget me for a month, flood me in a panic, then Google 'why is my plant sad' at 2 a.m. I am not sad. I am drowning—and you are the weather."

MAX_LENGTH = 199
DEFAULT_OUTPUT = Path("/output/entry.txt")
LOCAL_OUTPUT = Path(__file__).resolve().parent / "output" / "entry.txt"


def pick_output() -> Path:
    """Prefer /output/entry.txt; fall back to a local output/ dir."""
    try:
        DEFAULT_OUTPUT.parent.mkdir(parents=True, exist_ok=True)
        return DEFAULT_OUTPUT
    except OSError:
        return LOCAL_OUTPUT


def main() -> int:
    if not 1 <= len(LINE) <= MAX_LENGTH:
        raise ValueError(f"entry must be 1-{MAX_LENGTH} characters, got {len(LINE)}")
    target = pick_output()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} characters to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

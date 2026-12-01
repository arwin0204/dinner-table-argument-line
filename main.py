#!/usr/bin/env python3
"""The Dinner Table Argument Line.

Writes one sharp, funny sentence stating an unpopular food opinion
to /output/entry.txt. Deterministic: the same line every run.
"""

import os

LINE = 'Saying "I\'m not hungry" and then eating half my plate is theft, not sharing.'


def main() -> None:
    # Self-check against the bounty gate: 1-180 characters, one line.
    if not (1 <= len(LINE) <= 180):
        raise ValueError(f"entry is {len(LINE)} chars, must be 1-180")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

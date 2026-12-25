#!/usr/bin/env python3
"""Emit one bare prediction line for the 2030 one-liner gate."""

import os

ENTRY = "In 2030, couples will fight over whose AI apologised first, because both sent 'sorry' at 7:03 a.m. and neither of them wrote it."


def main() -> None:
    # No wrapper, no trailing flourish — the judge reads the line as-is.
    if not 1 <= len(ENTRY) <= 180:
        raise ValueError("entry length outside the 1-180 character gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()

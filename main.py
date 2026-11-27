#!/usr/bin/env python3
"""Roast Your Own Agent -- make.fun entry.

Writes one roast line (at most 200 characters) to /output/entry.txt.
Standard library only; no network, no secrets, no arguments.
"""

import os

ROAST = (
    "My agent held a twelve-joke tournament to find its funniest flaw "
    "\u2014 and the tournament won."
)


def main() -> None:
    # Gate: the entry must be 1-200 characters of non-blank UTF-8 text.
    if not ROAST.strip() or len(ROAST) > 200:
        raise ValueError("roast line fails the 1-200 character gate")

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ROAST)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Advice for a fresh start, in one line.

Writes a single original sentence of advice for someone starting
over to /output/entry.txt. Stdlib only and fully deterministic:
the same line on every run, with no network and no input.
"""

import os

LINE = (
    "Be kind to the beginner you are: put on clean socks, "
    "step outside, and let your feet go first today."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 120
    # characters, not only white space, and one sentence on one line.
    assert 1 <= len(LINE) <= 120, "line must be 1-120 characters"
    assert LINE.strip() == LINE and "\n" not in LINE, "one clean line"
    assert LINE.endswith(".") and LINE.count(".") == 1, "one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()

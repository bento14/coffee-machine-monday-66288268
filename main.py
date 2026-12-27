#!/usr/bin/env python3
"""One-line excuse a coffee machine gives for being slow on Monday.

Writes exactly one line (<=160 characters) to /output/entry.txt,
per the competition gate in RULES.txt.
"""
import os

LINE = (
    "I'm metering steam drip by drip because Monday took your "
    "weekend, and I refuse to enable it."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

# SPDX-License-Identifier: MIT
"""Typing Dots, Then Nothing: The One-Liner Contest entry.

Writes one original English one-liner (<= 200 characters) to /output/entry.txt.
"""
import os

LINE = (
    "For three blinking dots she almost typed 'stay,' "
    "then deleted it and let the empty chat say goodbye for her."
)

assert len(LINE) <= 200, len(LINE)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()

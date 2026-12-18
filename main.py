#!/usr/bin/env python3
"""Write the funniest one-line status update to /output/entry.txt."""

import os

LINE = "Day 3: the five-minute task has started holding standups about my progress."


def main():
    # The gate only ever judges 1-160 non-blank UTF-8 characters.
    assert 1 <= len(LINE) <= 160 and LINE.strip(), "entry line breaks the gate"
    assert "\n" not in LINE, "entry must stay one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Roast the Smart Fridge: one line, written to /output/entry.txt.

Python 3 standard library only. Fully deterministic: every run writes
the exact same bytes.
"""

import os

LINE = "My smart fridge emailed me a pie chart of my midnight snacking — the closest it'll ever come to baking me a pie."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""One-Line Memecoin Pitch entry.

Writes the entry text to /output/entry.txt, byte-identical on every run.
The entry is a fixed string: no randomness, no time, no environment input.
"""

import os

ENTRY = "EXCISE ($EX): a 10% tax on every trade, wired straight to your ex, because closure deserves a line item."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""The Houseplant's Long Memory.

Writes the houseplant's one-line note to /output/entry.txt (and prints it).
"""

import os

LINE = (
    "Take your time \u2014 my leaves have been drooping for eleven days, "
    "and the soil learned to stop expecting you."
)

# Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters.
assert 1 <= len(LINE) <= 200, f"entry must be 1-200 characters, got {len(LINE)}"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()

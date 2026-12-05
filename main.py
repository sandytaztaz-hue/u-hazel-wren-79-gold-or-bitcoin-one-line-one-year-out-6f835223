#!/usr/bin/env python3
"""Gold or Bitcoin: one line, one year out.

Writes the entry line to /output/entry.txt and prints it. The line picks
Bitcoin as the better store of value a year from today, on the case that
its crash is already priced in while gold's safety premium has already
failed this year.
"""

import os

ENTRY = (
    "Bitcoin: 66% off its high at $42,887 after a 29% weekly flush; "
    "the crash is priced in, while gold at $3,796 is 32% off its "
    "January peak."
)


def main():
    # The gate allows 1-140 characters of non-whitespace UTF-8 text;
    # fail loudly here rather than shipping an invalid entry.
    assert 1 <= len(ENTRY.strip()) <= 140, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes — writes one patch-note line to /output/entry.txt."""

import os

LINE = "Known issue: the fridge hides food from adults standing directly in front of it. Workaround: ask someone else to look."

def main():
    assert 1 <= len(LINE) <= 180, f"line is {len(LINE)} chars, must be 1-180"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()

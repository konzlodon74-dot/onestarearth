#!/usr/bin/env python3
"""One-star review of Planet Earth: writes the entry line to /output/entry.txt."""

import os

ENTRY = "Came for the free oxygen, can't leave because of gravity, and the locals keep setting the place on fire. Again. One star."


def main():
    line = ENTRY
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert line.strip(), "entry must not be only whitespace"
    n = len(line)
    assert 1 <= n <= 159, f"entry must be 1..159 characters, got {n}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(line)
    print(n)


if __name__ == "__main__":
    main()

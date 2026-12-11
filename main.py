#!/usr/bin/env python3
"""Print the one-line excuse and write it to /output/entry.txt."""

import os

ENTRY = (
    "— all 400 tests used test@test.com and a cart I seeded in March; at "
    "3:07 a.m. our first real customer, Mrs O'Brien, clicked Pay twice, "
    "and her apostrophe took checkout down."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()

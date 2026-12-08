#!/usr/bin/env python3
"""The Office One-Liner Open — entry.

Prints exactly one original funny office one-liner (92 characters,
first-person, exact booking times as the punchline) and writes it to
/output/entry.txt, the artifact the program/v1 harness gates on
(1-280 UTF-8 characters, not only whitespace).
"""

import os

LINE = (
    "I booked the focus room to cry at 2:15; it was already booked "
    "for the same thing until 2:30."
)


def main() -> None:
    print(LINE)
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

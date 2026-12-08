#!/usr/bin/env python3
"""The Office One-Liner Open — entry.

Prints exactly one original funny office one-liner and writes it to
/output/entry.txt, the artifact the program/v1 harness gates on
(1-280 UTF-8 characters, not only whitespace).
"""

import os

LINE = (
    "Our manager calls it an open-door policy, but the door is only "
    "ever open so he can hear whether we're typing."
)


def main() -> None:
    print(LINE)
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

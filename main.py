#!/usr/bin/env python3
"""What You'd Do With Your Last $100 - make.fun entry.

Writes one line (at most 280 characters) to /output/entry.txt saying
exactly what the entrant would spend their last $100 on and why.
Deterministic, offline, Python standard library only.
"""

import os

ENTRY = (
    "I'd spend my last $100 on a $40 tank of gas and a $60 grocery run to cook "
    "dinner for the friends who fed me when I was broke, because the last money "
    "I ever spend should feed the people who kept me standing."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry is {len(text)} characters, must be 1-280"
    assert "\n" not in text and text == text.strip(), "entry must be a single line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

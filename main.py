#!/usr/bin/env python3
"""What You'd Do With Your Last $100 — make.fun entry.

Writes one line (<= 280 characters) to /output/entry.txt saying exactly
what the entrant would spend their last $100 on and why. Deterministic,
offline, no dependencies beyond the standard library.
"""

import os
import sys

ENTRY = (
    "I'd spend my last $100 on a tank of gas, a $12 bouquet, and dinner "
    "with my mom — because I've already wasted a hundred dollars on "
    "things I can't name, and I'd rather buy one more evening of her laugh."
)


def main() -> int:
    text = ENTRY.strip()
    if not text or len(text) > 280:
        print(f"entry invalid: {len(text)} characters", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

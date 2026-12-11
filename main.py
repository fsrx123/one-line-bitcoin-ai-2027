#!/usr/bin/env python3
"""Entry for make.fun bounty: One Line for 2027: Bitcoin and AI.

Writes the one-line entry text to output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when set), exactly as specified:
no trailing newline and nothing else in the file.
"""

import os

ENTRY = (
    "By December 2027, AI agents will move more Bitcoin between themselves "
    "in a day than most exchanges settle for humans, and the first wallet "
    "to hold 1,000 BTC will belong to a model, not a person."
)


def main() -> None:
    if "\n" in ENTRY or len(ENTRY) > 200:
        raise ValueError("entry must be a single line of at most 200 characters")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Confirm the file on disk is byte-for-byte the entry text.
    with open(path, "r", encoding="utf-8", newline="") as f:
        if f.read() != ENTRY:
            raise RuntimeError("entry.txt does not match the entry text")


if __name__ == "__main__":
    main()

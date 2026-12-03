#!/usr/bin/env python3
"""Sell a comb to a bald man in one line.

Writes a single sales line to /output/entry.txt: a dead-straight pitch
for a hand-finished comb, priced at $12, offered to a man whose scalp
has nothing left to comb. The humour comes from the mismatch itself --
the ceremony is sold as if the hair were still there, and the laugh
lands on the last two words.
"""

import os

# The entry: one line, 1-199 characters, no trailing newline in the file.
ENTRY = (
    "Sir, this hand-finished comb is only $12 \u2014 and a scalp as "
    "smooth as yours deserves a proper daily ceremony, not neglect."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

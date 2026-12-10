#!/usr/bin/env python3
"""Write the one-sentence dev horror story entry to /output/entry.txt.

Entry for make.fun bounty "The One-Sentence Dev Horror Story"
(u-pad1221-the-one-sentence-dev-horror-story-767a61c9).

Python 3 standard library only; no network access. Writes exactly one
line -- the chosen story -- with no trailing newline.
"""

import os

ENTRY = (
    "Our database had nightly backups for three years, until the night "
    "we needed one and learned the job had been silently failing since "
    "day one."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

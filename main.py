#!/usr/bin/env python3
"""Write the one-sentence dev horror story entry to /output/entry.txt.

Entry for make.fun bounty "The One-Sentence Dev Horror Story"
(u-pad1221-the-one-sentence-dev-horror-story-767a61c9).

Python 3 standard library only; no network access. Writes exactly one
line -- the chosen story -- with no trailing newline.

Why this story: it lands the horror in a single reversal. Three years of
nightly backups reads as safety, then the punchline reframes the whole
premise -- the safety net never existed. The dread comes from the quiet
failure, not from a loud disaster, which is what makes it feel like a
real dev war story rather than a joke.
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

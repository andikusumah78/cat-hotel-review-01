#!/usr/bin/env python3
"""Cat Hotel Review: One Line, No Mercy.

Writes the cat's one-line hotel review of its human — 124 characters —
to /output/entry.txt, where the sealed scorer reads it.

Pure standard library, no network, deterministic: every run writes the
exact same bytes.
"""

import os

REVIEW = (
    "Five stars for the sunbeam suite and a chef who opens tins on "
    "demand; one star off because the bed keeps leaving for 'work'."
)


def main() -> None:
    # The sealed scorer only accepts 1-159 characters; fail loudly here
    # instead of shipping an invalid entry.
    if not 1 <= len(REVIEW) <= 159:
        raise SystemExit(f"review is {len(REVIEW)} characters, must be 1-159")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()

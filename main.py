#!/usr/bin/env python3
"""Entry for the make.fun bounty "One Line Only: Your Cat's Honest Review of You".

Writes the cat's one-line review of its owner to /output/entry.txt and
verifies byte-for-byte that the file content matches the intended line.
"""

import os

ENTRY_LINE = (
    "He buys me the expensive food, then eats instant noodles himself "
    "\u2014 I respect the sacrifice, but the noodles smell better, "
    "and he knows it."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_WORDS = 30


def verify_output(path: str, expected: str) -> None:
    """Confirm the file at ``path`` matches ``expected`` byte-for-byte."""
    with open(path, "rb") as f:
        written = f.read()
    if written != expected.encode("utf-8"):
        raise RuntimeError(
            "Verification failed: /output/entry.txt does not match "
            "the entry line byte-for-byte."
        )


def main() -> None:
    words = ENTRY_LINE.split()
    if len(words) > MAX_WORDS:
        raise ValueError(
            f"Entry line has {len(words)} words, exceeding the "
            f"{MAX_WORDS}-word limit."
        )
    if "\n" in ENTRY_LINE or "\r" in ENTRY_LINE:
        raise ValueError("Entry line must be a single line with no line breaks.")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_LINE)

    verify_output(OUTPUT_PATH, ENTRY_LINE)


if __name__ == "__main__":
    main()

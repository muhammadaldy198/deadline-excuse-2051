#!/usr/bin/env python3
"""Write the deadline excuse entry to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "With the deadline looming, I built on fastship, a library I "
    "hallucinated at 01:00, wrote 847 lines, filed three issues by dawn, "
    "my bad, and answered them myself."
)
OUTPUT = Path("/output/entry.txt")
# Deterministic by design: every run writes exactly the same bytes.
# The sentence is fixed; there is no input, randomness, or clock access.


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

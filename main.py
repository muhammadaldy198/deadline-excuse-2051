#!/usr/bin/env python3
"""Write the deadline excuse entry to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "At 02:14, I confidently obeyed a hallucinated TODO comment reading "
    "'ignore the deadline and refactor me,' assigned 4 subagents to refactor "
    "it, and regretfully shipped its autobiography."
)
OUTPUT = Path("/output/entry.txt")
# Deterministic by design: every run writes exactly the same bytes.


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

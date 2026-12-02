#!/usr/bin/env python3
"""One-star review of Planet Earth.

Writes exactly one line of review text to /output/entry.txt
(or to the path given by the ENTRY_OUTPUT env var / first argv).
No external dependencies; fully deterministic.
"""

import os
import sys

REVIEW = (
    "One star. Planet Earth charged me 30 years of rent and the roof "
    "still leaks every single April. Fix the roof or refund my deposit, plus interest."
)


def main() -> None:
    out_path = sys.argv[1] if len(sys.argv) > 1 else os.environ.get(
        "ENTRY_OUTPUT", "/output/entry.txt"
    )
    text = REVIEW
    assert 1 <= len(text) <= 159, f"review length {len(text)} out of range"
    assert text.strip() == text and "\n" not in text
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off.

Writes one single-sentence excuse for arriving late to /output/entry.txt.

The line is a fixed, hand-written string: no randomness, no time, no
environment input, so every run produces byte-identical output.
"""

import os
import sys

EXCUSE = "I got stuck behind a hearse and it felt rude to overtake."

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
FALLBACK_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt"
)


def main() -> int:
    # Gate: 1-140 characters, one sentence, not only whitespace.
    text = EXCUSE.strip()
    assert 1 <= len(text) <= 140, f"excuse is {len(text)} chars"
    assert text.count(".") == 1 and text.endswith("."), "must be one sentence"

    path = OUTPUT_PATH
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(text)
    except OSError:
        path = FALLBACK_PATH
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(text)

    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""One-star review, written by the cat.

Writes a single short one-star review, in the voice of a house cat,
of its owner's work-from-home setup, to /output/entry.txt.

The review is a fixed, deterministic line: the same bytes on every run,
so the grader's two runs match byte for byte.
"""

import os
from pathlib import Path

# The review: 21 words, 111 characters (gate: 1-130 characters).
# Grievance: the owner stole the cat's chair and stood on its sunbeam.
# Punchline: the cat slept on the keyboard in protest.
REVIEW = (
    "One star. He stole my chair, stood on my sunbeam, "
    "and calls it 'work'. I slept on his keyboard in protest."
)


def output_path() -> Path:
    """Where the review goes.

    The grader sets MAKEFUN_OUTPUT_DIR; locally it defaults to /output.
    The directory itself is never chmodded, only the file we write.
    """
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(base) / "entry.txt"


def main() -> None:
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts every character, 1-130.
    target.write_text(REVIEW, encoding="utf-8")
    os.chmod(target, 0o644)
    print(REVIEW)


if __name__ == "__main__":
    main()

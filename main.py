"""The One-Sentence Dev Horror Story (make.fun program/v1).

Writes a single one-sentence developer horror story (120 characters,
well inside the 1-200 character gate) to /output/entry.txt.

Pure Python standard library only; deterministic output.
"""

import os

STORY = (
    "At 3 a.m. the pager woke you for a service you deleted six months ago, "
    "and the logs showed it had never stopped running."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()

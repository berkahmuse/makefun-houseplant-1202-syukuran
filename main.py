"""Houseplant complaint entry: writes one text to /output/entry.txt.

The line is a deadpan text from a plant ghosted for seven days:
the dust settling on its leaves has become its longest relationship.
"""

import os

LINE = (
    "Day seven, no water: you ghosted me so completely "
    "the dust on my leaves is my longest relationship."
)


def main() -> None:
    words = LINE.split()
    assert 1 <= len(words) <= 20, len(words)
    assert 1 <= len(LINE) <= 140, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

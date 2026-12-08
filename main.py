#!/usr/bin/env python3
"""Write the houseplant's one-line review of its owner: a single sentence
from the plant's point of view — under-watered, moved when it blocks the TV,
and called thriving while it survives out of spite."""
import os

ENTRY = "One star: he waters me when I droop, moves me when I block the TV, and tells guests I'm thriving — I'm surviving out of spite."

# The entry is one line, exactly 126 characters, with no trailing newline.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""One Line, One Whole Story — make.fun entry.

Writes a single line holding a complete tiny story to /output/entry.txt:
a character, a turn, and an ending that lands.
"""

import os

STORY = (
    "For forty years after the sea took his wife, the lighthouse keeper "
    "kept the lamp burning every night; the night he finally stopped "
    "waiting, her boat came home."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(STORY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

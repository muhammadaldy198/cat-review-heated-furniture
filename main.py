#!/usr/bin/env python3
"""Write one cat's honest review line to /output/entry.txt."""
import os

# Gate: UTF-8 text, 1-120 characters, one line.
LINE = "Four stars: excellent heated furniture — docked one because it keeps typing underneath me."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

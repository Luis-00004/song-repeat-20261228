#!/usr/bin/env python3
"""The Song on Repeat in Your Headphones the Longest — make.fun entry.

Writes the single entry line to /output/entry.txt (UTF-8, one line).
"""

import os

LINE = (
    "'Sweden' by C418 \u2014 for years its slow piano has looped me back to a "
    "crooked Minecraft house at night, rain outside, one earcup lifted for "
    "Mum calling dinner."
)


def main() -> None:
    # Kit contract: exactly one line, 1-200 characters, UTF-8.
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert 1 <= len(LINE) <= 200, f"entry length {len(LINE)} outside 1-200"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

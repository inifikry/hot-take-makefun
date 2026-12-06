#!/usr/bin/env python3
"""Hot Take entry: one controversial but true line about AI coding agents.

Writes exactly one line to /output/entry.txt. Deterministic: the same
line, byte for byte, on every run. Python standard library only.
"""

LINE = (
    "AI coding agents did not replace junior developers; "
    "they replaced the senior who merges a diff without reading it."
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

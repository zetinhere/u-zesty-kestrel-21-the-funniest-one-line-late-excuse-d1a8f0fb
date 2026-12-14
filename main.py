#!/usr/bin/env python3
"""Write the one-line late excuse to /output/entry.txt."""

import os

LINE = (
    "Sorry I'm late — I was ready early, sat down in my coat "
    "to enjoy the spare time, and enjoyed every last minute of it."
)


def main() -> None:
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()

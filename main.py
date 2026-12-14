#!/usr/bin/env python3
"""Write one short excuse for being late to /output/entry.txt.

Stdlib only, no network, deterministic: the same line every run.
Falls back to ./output/entry.txt when /output is not writable.
"""

import os

LINE = (
    "Sorry I'm late — I was ready early, shoes on, sat on the bed "
    "'for one minute,' and woke up in a different part of the morning."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        os.makedirs("./output", exist_ok=True)
        with open("./output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Write the chosen ice pitch to /output/entry.txt.

Stdlib only, no network, deterministic: the line is a literal.
"""

import os

LINE = (
    "Sir, you are a penguin who lives on the equator, which makes you my only "
    "honest customer: one cube for each sunburned foot, and for once the ice "
    "is not the joke, the sun is."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

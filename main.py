"""Write the ice pitch to entry.txt in the output directory.

Stdlib only, no network, deterministic: the entry is a literal.

The pitch targets the Galapagos penguin, the only penguin living in
equatorial heat, where it shades its feet to keep them from
overheating. Every other penguin already stands on free ice, so this
one is the seller's only honest customer: two ice cubes, one per
foot, and the sun finally loses.
"""

import os

SETUP = "Galapagos penguin, shading your feet with a cactus? "
TURN = "You're my only honest customer: "
OFFER = "two ice cubes, one per foot, "
PUNCH = "and the sun finally loses."
ENTRY = SETUP + TURN + OFFER + PUNCH


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

"""Write the ice pitch to entry.txt in the output directory.

Stdlib only, no network, deterministic: the entry is a literal.

The pitch targets an emperor penguin father: he balances one egg on
his feet for about sixty-five days without a meal, so an ice egg cup
that holds the egg steady is the one thing he actually needs. The
closing turn frees his toes from holding up the family.
"""

import os

SETUP = "Sixty-five days, one egg, two feet, no meals? "
OFFER = "Our ice egg cup holds it steady, so your toes can finally "
TURN = "do something besides hold up the family."
ENTRY = SETUP + OFFER + TURN


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

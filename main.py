"""Write the ice pitch to entry.txt in the output directory.

Stdlib only, no network, deterministic: the entry is a literal.
"""

import os

ENTRY = (
    "Sixty-five days, one egg, two feet, no meals? "
    "Our ice egg cup holds it steady, so your toes can finally "
    "do something besides hold up the family."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

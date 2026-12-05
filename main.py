"""Entry for make.fun bounty u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae.

Writes the excuse a developer blurts out in the first second after
deleting the production database to entry.txt.
"""

import os

# The blurt opens with relief (replica intact) and then confesses the
# real disaster: the wrong database died first, picked purely because
# its hostname sounded nicer. Panic logic, not malice.
EXCUSE = (
    "The good news is the replica is intact. "
    "The bad news is I dropped that one first "
    "because it had a friendlier hostname."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()

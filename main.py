"""One Line Only: Your Cat's Honest Review of You — entry for Akun 2.

Writes a single cat-review one-liner (110 characters, within the 1-120
gate) to <MAKEFUN_OUTPUT_DIR>/entry.txt using only the stdlib.
"""

import os

TEXT = (
    "Doors shut, dinner 11 minutes late, and he calls it love. "
    "'Open it, Dave, or the 3 a.m. concert starts.' \u2605\u2606\u2606\u2606\u2606"
)


def main():
    if not 1 <= len(TEXT) <= 120:
        raise ValueError("entry length %d outside 1-120" % len(TEXT))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

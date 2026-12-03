"""One Line Only: Your Cat's Honest Review of You — entry for Akun 2.

Writes a single cat-review one-liner (110 characters, within the 1-120
gate) to <MAKEFUN_OUTPUT_DIR>/entry.txt using only the stdlib.
"""

import os
from dataclasses import dataclass

# REVISER: structural rewrite of cat-review-you-akun2 for u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af — entry output unchanged


@dataclass(frozen=True)
class EntrySpec:
    """The single line this entry writes, plus its length gate."""

    text: str
    min_len: int = 1
    max_len: int = 120


class LineComposer:
    """Assembles the cat-review line from its staccato clauses."""

    CLAUSES = (
        "Doors shut, dinner 11 minutes late, and he calls it love.",
        "'Open it, Dave, or the 3 a.m. concert starts.'",
    )
    RATING = "\u2605\u2606\u2606\u2606\u2606"

    @classmethod
    def compose(cls) -> str:
        return " ".join([*cls.CLAUSES, cls.RATING])


class EntryValidator:
    """Enforces the 1-120 character gate before anything is written."""

    def __init__(self, spec: EntrySpec):
        self.spec = spec

    def validate(self) -> None:
        if not self.spec.min_len <= len(self.spec.text) <= self.spec.max_len:
            raise ValueError(
                "entry length %d outside 1-120" % len(self.spec.text)
            )


class EntryWriter:
    """Writes the validated line to <MAKEFUN_OUTPUT_DIR>/entry.txt."""

    def __init__(self, spec: EntrySpec):
        self.spec = spec

    def output_path(self) -> str:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        os.makedirs(out_dir, exist_ok=True)
        return os.path.join(out_dir, "entry.txt")

    def write(self) -> str:
        path = self.output_path()
        with open(path, "w", encoding="utf-8") as f:
            f.write(self.spec.text)
        os.chmod(path, 0o644)
        return path


def build_spec() -> EntrySpec:
    return EntrySpec(text=LineComposer.compose())


def main() -> None:
    spec = build_spec()
    EntryValidator(spec).validate()
    EntryWriter(spec).write()


if __name__ == "__main__":
    main()

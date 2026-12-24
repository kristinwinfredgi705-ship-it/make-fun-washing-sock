#!/usr/bin/env python3
"""Write the washing machine's excuse to ``/output/entry.txt``.

The bounty wants exactly one line of English, 160 characters or
fewer, in the machine's own first-person voice, explaining why it
ate one sock. Concrete petty detail comes first in the judging,
then a convincing machine voice, then a punchline saved for the
back half of the line.

So this machine does not plead mystery. It keeps accounts. Six
wet jeans get jammed into a 29-minute quick wash that was never
built for them, its filter is never cleaned, and the coins that
turn up in its drum get fished out like rent the owner thinks
the machine owes. Against that ledger, one left striped sock is
not theft; it is the tip the machine finally collected for
itself, and that word is held back to the very end.
"""

import os
from pathlib import Path

# The gate: UTF-8 text of 1 to 160 characters, not only white
# space. The line stays well under the cap, so the trailing
# newline can never push the file over it.
MAX_CHARS = 160

# Three beats, kept apart so the revision pass can sharpen one
# without quietly breaking the sentence: the owner's habits, the
# coins treated as rent, and the sock collected as a tip.
GRUDGE = "You jam six wet jeans into my 29-minute quick wash, never clean my filter"
RENT = "then fish out my coins like rent"
PUNCHLINE = "so I kept your left striped sock as my tip"


def build_line() -> str:
    """Assemble the excuse and check it against the bounty's form.

    One line, the machine speaking for itself, no quotation marks
    around the whole thing, inside the character gate. Checking
    here means a careless edit to any beat fails loudly at build
    time instead of shipping an off-form entry to the judge.
    """
    for beat in (GRUDGE, RENT, PUNCHLINE):
        if not beat or beat != beat.strip():
            raise ValueError(f"beats must be trimmed, got {beat!r}")
        if any(ch in beat for ch in "\n\r\t\""):
            raise ValueError(f"beats must stay one clean line: {beat!r}")
        if beat.endswith("."):
            raise ValueError(f"only the whole line ends it: {beat!r}")
    line = f"{GRUDGE}, {RENT} — {PUNCHLINE}."
    if "I kept your left striped sock" not in line:
        raise ValueError("the machine must confess in first person")
    if not line.endswith("as my tip."):
        raise ValueError("the punchline must land at the end")
    if "  " in line:
        raise ValueError("the line must not contain double spaces")
    if not line.strip():
        raise ValueError("the line must not be only white space")
    if not 1 <= len(line) <= MAX_CHARS - 1:
        raise ValueError(f"line is {len(line)} chars, limit is {MAX_CHARS}")
    return line


def output_path() -> Path:
    """Return where the entry belongs, honouring a local override."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    text = build_line() + "\n"
    path = output_path()
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    except OSError:
        # Local runs may not be allowed to create /output. The
        # graded sandbox provides it, so this fallback only
        # helps when running the entry at home.
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(text, encoding="utf-8")
    print(text, end="")


if __name__ == "__main__":
    main()

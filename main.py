#!/usr/bin/env python3
"""Your Fridge Light Saw Everything at 3 A.M. -- one-line witness entry.

WIN METHOD: three ORIGINAL candidates drafted in-session; only the
sharpest is submitted.

A (CHOSEN, 32 words): "I testify: at 3:07 he ate his wife's
DO-NOT-TOUCH tiramisu with a teaspoon, barefoot in my light, then
levelled the cocoa with a butter knife so the missing corner looked
like settling."
Why A wins: witness-stand voice from the first two words, a named
food with an owner's warning label (petty betrayal, not just a diet),
an exact time, the small teaspoon of a man pretending restraint, and
a cover-up twist closer -- levelling the cocoa so theft reads as
settling. Every detail is evidence.

B (rejected): "At 3:12 he drank pickle brine straight from the jar,
ate four cold dumplings over the sink, and whispered 'this doesn't
count' -- to me, the only witness, as if darkness were an alibi."
Why not: vivid, but "this doesn't count" is the most-told midnight
snack gag there is, and the alibi closer explains the joke.

C (rejected): "He opened me at 3:04 for 'one grape,' ate eleven, two
slices of mortadella and the emergency cheesecake, then blamed the
cat in a note he left on the counter."
Why not: the escalating list is fun, but blaming the cat is a
familiar punchline and the note needs a second scene to land.

The program assembles the chosen line from its five beats, gates it
(one line, one sentence, pinned counts, beat order, twist last,
banned rejected-candidate material), prints it, and writes it
byte-exact to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback ./entry.txt).
Standard library only, fully deterministic.
"""

import hashlib
import os
import stat
import sys

BEATS = (
    "I testify: at 3:07",
    "he ate his wife's DO-NOT-TOUCH tiramisu with a teaspoon,",
    "barefoot in my light,",
    "then levelled the cocoa with a butter knife",
    "so the missing corner looked like settling.",
)

EXPECTED_WORDS = 32
EXPECTED_CHARS = 185
EXPECTED_BYTES = 186
EXPECTED_SHA256 = "5258e9bbf6d495766ac592425408997d1483318683e58668341af0e9ea50259f"
BANNED = (
    "pickle brine",
    "dumplings",
    "doesn't count",
    "alibi",
    "one grape",
    "mortadella",
    "cheesecake",
    "blamed the cat",
    "midnight snack",
    "leftovers",
)


def build_entry() -> str:
    return " ".join(BEATS)


def check_entry(entry: str) -> None:
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if not entry.endswith(".") or entry.count(".") != 1:
        raise ValueError("entry must be one sentence ending in a full stop")
    if len(entry) != EXPECTED_CHARS:
        raise ValueError(f"expected {EXPECTED_CHARS} chars, got {len(entry)}")
    if len((entry + "\n").encode("utf-8")) != EXPECTED_BYTES:
        raise ValueError("entry.txt byte count drifted from its pin")
    digest = hashlib.sha256((entry + "\n").encode("utf-8")).hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError("entry.txt SHA-256 drifted from its pin")
    words = entry.split()
    if len(words) != EXPECTED_WORDS:
        raise ValueError(f"expected {EXPECTED_WORDS} words, got {len(words)}")
    if not 25 <= len(words) <= 40:
        raise ValueError("entry must stay within 25-40 words")
    positions = [entry.index(beat) for beat in BEATS]
    if positions != sorted(positions):
        raise ValueError("beats out of order")
    if not entry.endswith(BEATS[-1]):
        raise ValueError("twist beat must close the line")
    for phrase in BANNED:
        if phrase in entry.lower():
            raise ValueError(f"banned phrase present: {phrase}")
    for anchor in ("3:07", "tiramisu", "teaspoon", "butter knife", "settling"):
        if entry.count(anchor) != 1:
            raise ValueError(f"anchor must appear once: {anchor}")


def write_entry(entry: str) -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    path = os.path.join(out_dir, "entry.txt")
    data = (entry + "\n").encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    os.chmod(path, 0o644)
    with open(path, "rb") as handle:
        if handle.read() != data:
            raise ValueError("entry.txt read-back is not byte-exact")
    if stat.S_IMODE(os.stat(path).st_mode) != 0o644:
        raise ValueError("entry.txt mode must be 0644")
    return path


def main() -> int:
    entry = build_entry()
    check_entry(entry)
    write_entry(entry)
    print(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""The Pillow's Alibi: one funny line, spoken by the pillow.

Brief: one English line, up to 160 characters, in which a pillow
defends itself for making its owner late. Judged head-to-head on an
unexpected punchline, a distinct pillow voice, and immediate clarity.

Three original candidates drafted for this entry:

1. "Your alarm rang at 6:30; I muffled it under my left corner
   because you drooled on me all night and called it 'sleeping
   together.'"
   Rejected: the drool gag is familiar, and muffling an alarm is
   the excuse every pillow would give, so the voice is generic.

2. "At 6:47 I hid your phone in my pillowcase seam - not to make
   you late, but because it buzzed against my feathers like a
   trapped bee all night."
   Rejected: vivid, but the bee simile needs a beat to untangle
   and the pillow sounds more annoyed than guilty and defiant.

3. "I held you till 7:42 because at 7:15 you told the blanket I'm
   'just foam' - foam heard, and foam releases no hostage without
   an apology."
   Chosen: exact times as evidence, the blanket as a witness the
   owner insulted the pillow in front of, a grudge only foam
   could hold, and the hostage-negotiation twist lands last in
   one clear reading. 136 characters, inside the 160 limit.
"""

import os
import sys

LINE = (
    "I held you till 7:42 because at 7:15 you told the blanket "
    "I'm 'just foam' \u2014 foam heard, and foam releases no "
    "hostage without an apology."
)

MAX_CHARS = 160


def output_path() -> str:
    """Where the grader reads the entry: /output/entry.txt.

    An output-directory environment variable, when the harness
    sets one, names that directory instead.
    """
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        directory = os.environ.get(var)
        if directory:
            return os.path.join(directory, "entry.txt")
    return "/output/entry.txt"


def validate(line: str) -> None:
    """Enforce the gate locally: UTF-8 text, 1 to 160 characters,
    not only white space, and a single line."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS or not line.strip():
        raise ValueError(
            f"line is {len(line)} chars, outside 1..{MAX_CHARS}")


def main() -> int:
    try:
        validate(LINE)
    except ValueError as error:
        print(error, file=sys.stderr)
        return 1
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

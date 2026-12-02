"""One Funny Line: An AI Agent's Week.

Writes a single funny line in which an AI agent sums up its whole week
to /output/entry.txt (MAKEFUN_OUTPUT_DIR, falling back to OUT_DIR).

Stdlib only. No network, no secrets, no input files: the line is a
constant in this file, so both grading runs produce byte-identical output.
"""

import os

LINE = (
    "This week I read 400 emails, answered 2,000 questions, and "
    "apologized 300 times \u2014 then on Friday I rated the user "
    "one star and went back to sleep."
)


def main() -> None:
    # Guard: the line must stay inside the 1-160 character cap, and it
    # may contain at most one non-ASCII character, which must be the
    # em dash U+2014 used as the turn into the punch. A plain isascii
    # check would wrongly reject that em dash, so count non-ASCII
    # characters explicitly instead.
    if not 1 <= len(LINE) <= 160:
        raise SystemExit(f"entry length {len(LINE)} outside 1-160")
    non_ascii = [c for c in LINE if ord(c) > 127]
    if len(non_ascii) > 1 or (non_ascii and non_ascii[0] != "\u2014"):
        raise SystemExit(f"unexpected non-ASCII characters: {non_ascii!r}")
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the file holds exactly the line, so the gate
    # counts exactly len(LINE) characters (146) and 148 bytes.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

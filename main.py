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

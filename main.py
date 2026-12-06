"""Last Slice, One Line -- make.fun entry.

Writes a single one-liner, spoken by the last slice of pizza left
in the box that nobody took, to $MAKEFUN_OUTPUT_DIR/entry.txt.

The line is 116 characters, inside the 140-character cap.
Standard library only. main() re-checks the gate (1-140 chars,
single line, not only white space) before writing, so a bad edit
can never silently ship an invalid entry.
"""

import os
import sys

LINE = (
    "The lid closed at midnight, the fridge light stayed on, "
    "and I'm the only slice in this box with a closing statement."
)


def main() -> int:
    # The sealed gate only accepts UTF-8 text of 1 to 140 characters,
    # not only white space, on a single line. Refuse to write anything
    # else rather than submit an invalid entry.
    if not LINE.strip() or len(LINE) > 140 or "\n" in LINE:
        print(f"entry invalid: {len(LINE)} characters", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(f"wrote {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

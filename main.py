#!/usr/bin/env python3
"""Entry for make.fun: "Wallet Horoscopes for Next Week".

Writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback:
 /output/entry.txt): next week's horoscope for a crypto wallet. Stdlib
only, no network, fully deterministic.
"""

import os
import sys

LINE = (
    # Horoscope voice ("The stars say...") with a lived-in scene instead
    # of a one-note pun: the 3am chart check the tired degen judge does
    # himself, the whispered self-promise, and the punchline — he buys it
    # anyway, at 3am, like always. Painfully true of a real wallet week:
    # the joke is the behaviour, not stock "buy the dip" slang.
    "The stars say next week you'll check the chart at 3am, whisper "
    "'one more dip,' and buy it anyway."
)


def main() -> int:
    if not (1 <= len(LINE) <= 140):
        print(f"line length {len(LINE)} out of range 1-140", file=sys.stderr)
        return 1
    if len(LINE.split()) > 20:
        print(f"line has {len(LINE.split())} words, over the 20-word cap",
              file=sys.stderr)
        return 1
    if LINE != LINE.strip():
        print("line has leading/trailing whitespace", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write exactly the line, no trailing newline.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Read back and verify: the file must hold exactly the line, nothing more.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        print("entry.txt does not match the line after writing", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

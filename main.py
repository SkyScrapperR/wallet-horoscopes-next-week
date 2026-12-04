#!/usr/bin/env python3
"""Entry for make.fun: "Wallet Horoscopes for Next Week".

Writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback:
 /output/entry.txt): next week's horoscope for a crypto wallet. Stdlib
only, no network, fully deterministic.
"""

import os
import sys

LINE = (
    # A two-beat reversal instead of the live line's single 3am scene:
    # sell, watch it pump, buy it back higher -- the canonical degen
    # pain -- closed by "The stars warned you". Other candidates
    # scored and rejected: "call it strategy" (stock astrology +
    # stock slang, criterion 5); "moon is in Gas Fees" (fresh blend,
    # but "you'll make three" is unclear); "diamond hands" (stock
    # slang); "check the price 40 times, change nothing" (fresh pain,
    # but the closer is a feeling, not a punchline). Scored against the
    # live line ("...check the chart at 3am, whisper 'one more dip,'
    # and buy it anyway"): this one wins "painfully true" by a hair,
    # the live line wins freshness of phrasing ("whisper 'one more
    # dip'" is fresher than the well-worn sell-low-buy-high), so the
    # two are a toss-up -- NOT clearly better, NOT submitted; the
    # live entry stands.
    "Next week you'll finally sell \u2014 right before it pumps 40%, "
    "then buy it back higher. The stars warned you."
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

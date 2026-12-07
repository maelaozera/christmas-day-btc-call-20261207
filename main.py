#!/usr/bin/env python3
"""Write the Christmas Day Bitcoin forecast to /output/entry.txt.

Reads no input and needs no network: the analysis text is embedded
below and written verbatim to the output file.
"""

import os

TEXT = (
    "Bitcoin fell hard into early December, then bounced. "
    "BTC traded at $75,776 on 8 November, slid to $59,552 on 1 December, "
    "then fell sharply from $52,886 on 4 December to $45,365 on 5 December "
    "and $43,042 on 6 December. "
    "By 7 December it had recovered to $47,066, up 6.3% in 24 hours "
    "and 9% off the low. "
    "The $43,042 low held and the daily close above $47,000 confirms "
    "buyers are back, so this is a higher low, not a blip. "
    "The April 2024 halving still caps new supply; thin year-end "
    "liquidity explains the speed of the drop and snap-back. "
    "This call assumes no fresh macro shock and the low holds. "
    "Christmas Day 2026 call: $52,000, range $44,000-$58,000, "
    "confidence 55%. "
    "A daily close below $43,000 would invalidate it; a daily close "
    "above $54,000 opens the path to $60,000."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()

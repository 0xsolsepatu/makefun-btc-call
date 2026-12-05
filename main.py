#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case.

Writes one forecast text to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Standard library only; no input,
no network, no randomness, no clock. The forecast is a constant.
"""

import os

FORECAST = (
    "BTC $54,100 at 21:00 WIB, 5 Dec 2026. RSI 17, deeply oversold: "
    "the NSA quantum warning crashed BTC 12% to $50,730, though they "
    "said no immediate threat. 38.2% retracement of the "
    "$59,558-$50,730 drop: $54,100, first resistance. "
    "Close under $50,000 voids it."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the file must stay exactly 256 bytes, and a
    # newline would make it 257 and change the submitted text.
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORECAST)


if __name__ == "__main__":
    main()

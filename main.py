#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call — make.fun entry.

One-line price call for BTC tomorrow (Dec 11, 2026), anchored on a
verifiable 38.2% Fibonacci retracement of the Dec 5 low to Dec 10 high
bounce, with the US CPI release today (Dec 10) as the catalyst and
explicit invalidation levels from the 24h range.

Stdlib only. Writes the call to /output/entry.txt and prints it.
"""

import os

CALL = (
    # Level check: 51,081 - 0.382 * (51,081 - 43,018) = 51,081 - 3,080
    # = 48,001, so $48,150 sits just above the 38.2% retracement and
    # just below spot (~$48,700 at build time). Call is 146 characters,
    # inside the competition's 1-160 character gate.
    "$48,150 \u2014 38.2% retracement of the $43,018 (Dec 5 low) to "
    "$51,081 (Dec 10 high) bounce; CPI today, Dec 10; "
    "invalid above $50,990 or below $47,415."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(CALL)
    print(CALL)


if __name__ == "__main__":
    main()

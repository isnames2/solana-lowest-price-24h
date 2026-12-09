#!/usr/bin/env python3
"""Prediction: Solana's lowest price in the next 24 hours.

Writes one line to /output/entry.txt: a single exact predicted lowest
SOL price in USD for the next 24 hours, plus a few words on why.

Pure Python standard library. No network, no randomness, no input
files: the call is fixed at build time from market data observed on
2026-12-09, so every run produces byte-identical output.
"""

import os

# The call, grounded in market data observed 2026-12-09 ~13:00 JST:
#   SOL ~$59.60, 24h range $58.54-$61.14, down ~15% over 7 days.
#   BTC crashed to ~$44,200 on Dec 5 and SOL printed a $56.49 low
#   on Dec 6. A retest of that crash low is the bold, tradable call:
#   one more washout leg before buyers step in at the Dec 6 level.
ENTRY = "$56.50 \u2014 retests Dec 6's $56.49 crash low as BTC's $44,200 washout drags SOL down."


def main() -> None:
    # Self-check against the competition gate: 1-180 chars, one line.
    line = ENTRY.strip()
    assert 1 <= len(line) <= 180, "entry line out of bounds"
    assert "\n" not in line, "entry must be a single line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()

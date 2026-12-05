#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Ethereum price forecast entry for make.fun.

Writes one short Ethereum price forecast for the close of 6 December 2026
(the day after entries open, and the "tomorrow" the bounty asks about) to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Pure standard library, no network, no files read: the forecast text is a
fixed constant in this file, so two runs produce byte-identical output.

The call, grounded in the market as of 5 December 2026 ~23:20 WIB
(ETH ~$1,292-$1,307, Dec 5 open $1,564.60, intraday low $1,243.20,
Dec 4 close $1,414.43, Dec 3 close $1,614.46, down ~-20% over 7 days
and ~-37% over 1 month, record $3.76B of crypto liquidations on Dec 4):
ETH flushed to $1,243, its lowest since January 2023, on a liquidation
cascade that has now cleared the leveraged longs. The low was swept and
reclaimed, so with forced selling exhausted, thin weekend liquidity plus
short-covering lifts the oversold bounce back toward the $1,400 round
level. The invalidation is explicit: a close below $1,243 would mean the
sweep failed and the flush resumes toward $1,180.
"""

import os

# The forecast: one specific price for the close of 6 December 2026, plus
# one sentence of reasoning tied to that number and one sentence naming
# what would prove it wrong. 375 characters, inside the 1-600 gate.
ENTRY_TEXT = (
    "ETH closes 6 December 2026 at $1,380: after a record $3.76B "
    "liquidation flush drove ETH to $1,243 \u2014 its lowest since January "
    "2023 \u2014 forced selling is exhausted and the low was swept and "
    "reclaimed, so thin weekend liquidity plus short-covering lifts the "
    "oversold bounce back toward the $1,400 round level. Wrong if it "
    "closes below $1,243, then the flush resumes toward $1,180."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY_TEXT
    encoded = text.encode("utf-8")
    assert 1 <= len(text) <= 600, f"entry is {len(text)} chars, gate is 1-600"
    assert text.strip(), "entry must not be only whitespace"
    # Contract self-check: the forecast must name its target close date and
    # its specific price, otherwise the judge has nothing definite to read.
    assert "6 December 2026" in text, "entry must name the target close date"
    assert "$1,380" in text, "entry must name the specific price call"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(encoded)
    with open(path, "rb") as f:
        assert f.read() == encoded, "round-trip mismatch"
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()

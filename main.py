"""SOL $57.86: the $58.54 shelf cracks.

Entry for the make.fun bounty "Prediction: Solana's Lowest Price in
the Next 24 Hours". The program writes one short line to entry.txt in
the output directory: a single predicted lowest SOL price in USD for
the next 24 hours, plus a few words on why.

The call, made on 8 Dec 2026 with SOL near $60.70: price kept failing
under $61, the 24-hour low sat at $58.54 on a roughly -17% week, and
that repeated shelf looked more likely to be swept than defended.
$57.86 is one exact number, about 1.2% under the shelf: bold enough
to be a real position, close enough to the level that a liquidation
sweep through thin bids reaches it without a full capitulation.
"""

import os
from pathlib import Path

ENTRY = (
    "$57.86 \u2014 SOL keeps failing under $61, the $58.54 shelf is "
    "cracking on a -17% week, and thin bids invite one liquidation "
    "sweep before buyers defend."
)


def validate(entry: str) -> None:
    # The gate accepts 1 to 180 characters of UTF-8 text, and the judge
    # brief wants one exact price plus a reason: fail loudly rather
    # than write an entry that breaks either rule.
    assert 1 <= len(entry) <= 180, len(entry)
    assert entry.count("$57.86") == 1, "exactly one predicted price"
    assert "$58.54" in entry, "the reason names the level being swept"
    assert "\n" not in entry, "one line only"


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

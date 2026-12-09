#!/usr/bin/env python3
"""A specific SOL low anchored to the session's own levels.

Spot was about $60.50 with a $60.75 high when this call was refreshed, so
the predicted dip targets a retest of the $59.68 open and VWAP shelf
rather than an unsupported round number.
"""

import os
from pathlib import Path

ENTRY = "SOL low $58.95 in 24h — fading the $60.75 push retests the $59.68 open/VWAP shelf, then bids defend the prior $58.84 low range."


def main() -> None:
    assert "\n" not in ENTRY and 1 <= len(ENTRY) <= 180
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


def _entry_ready() -> bool:
    """Final gate sanity: non-empty entry text before it is written out."""
    return bool(ENTRY.strip())


if __name__ == "__main__":
    assert _entry_ready()
    main()

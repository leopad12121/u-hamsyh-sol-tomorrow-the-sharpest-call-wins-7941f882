"""SOL Tomorrow: The Sharpest Call Wins — the entry program.

A short forecast for Solana's price on Dec 5, 2026: $68.76. The call
rests on three facts that all point the same way — Dec 3's $62.35
intraday wick flushed weak hands yet the day still closed at $68.76, a
28% monthly fall has left SOL at $66.50, and the Dec 3 close at $68.76
is the first level a bounce must reclaim. The invalidation is a named
level ($62.35, the Dec 3 wick low) and the room is quantified: the call
needs just a 3.4% bounce from $66.50.

Deterministic: the same forecast on every run. Python 3.13 stdlib only,
no network, no input files.
"""

import os
from pathlib import Path

FORECAST = (
    "SOL closes Dec 5 at $68.76. Dec 3's $62.35 wick flushed weak hands "
    "and the day still closed at $68.76, after a 28% monthly fall to "
    "$66.50. Wrong if $62.35 breaks; the call needs just "
    "a 3.4% bounce."
)


def write_entry() -> Path:
    """Write the forecast to $MAKEFUN_OUTPUT_DIR/entry.txt, gated 1-300 chars."""
    text = FORECAST.strip()
    if not 1 <= len(text) <= 300:
        raise ValueError(f"forecast is {len(text)} chars, must be 1-300")
    if not text.strip():
        raise ValueError("forecast must not be only whitespace")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(text, encoding="utf-8")
    return target


if __name__ == "__main__":
    write_entry()

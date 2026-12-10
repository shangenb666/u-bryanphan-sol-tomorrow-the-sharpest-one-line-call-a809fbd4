"""SOL tomorrow: one exact price call with its catalyst.

SOL closed 9 Dec near $62.37 after a 4.5% squeeze. The call anchors
on the timed event that can unwind it: November core CPI at 8:30 ET
on 10 Dec, consensus +0.2%, called at +0.3%, with a venue-named
invalidation above $64.10 on Binance spot.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "SOL closes Dec 11 at $57.85: Nov core CPI prints +0.3% vs "
    "+0.2% consensus at 8:30 ET Dec 10, flushing $310M of longs; "
    "wrong above $64.10 Binance spot."
)
MAX_CHARS = 160  # gate: entry.txt holds 1 to 160 characters


def validate(text: str) -> None:
    """Reject anything the sealed gate would mark invalid."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, cap is {MAX_CHARS}")
    if "\n" in text:
        raise ValueError("entry must be a single line")


def main() -> int:
    try:
        validate(ENTRY)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    try:
        target.chmod(0o644)
    except PermissionError:
        pass
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

# Revision note: invalidation names Binance spot, not just a price.

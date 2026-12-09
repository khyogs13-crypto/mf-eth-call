"""ETH Tomorrow: Sharpest Price Call Wins.

Writes a single sharp ETH call for the next trading day to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The call is fixed text, decided when this entry was built on 9 Dec 2026:
ETH is trading near $1,433, down about 14% over the past week, with the
Dec 8 range at $1,407-$1,467. The Federal Reserve announces its December
decision on 9 Dec at 2:00pm ET, with markets pricing a 25bp hike to
4.00-4.25% and watching a hawkish dot plot. The call is bearish on that
catalyst, with invalidation at the Dec 8 high of $1,467.
"""

import os
import re
from pathlib import Path

CALL = (
    "ETH falls tomorrow as the Fed's expected 25bp hike to 4.00-4.25% "
    "and a hawkish dot plot punish risk assets. "
    "Wrong if ETH trades above $1,467."
)

# One exact invalidation price, e.g. $1,467 — no range, no approximation.
INVALIDATION_RE = re.compile(r"\$\d{1,3}(,\d{3})*")


def check_call(text: str) -> None:
    """The judge only counts a call with a direction, one catalyst and
    one exact invalidation level, in one or two sentences."""
    assert 1 <= len(text) <= 240, f"call is {len(text)} chars, must be 1-240"
    assert text and not text.isspace()
    sentences = [s.strip().rstrip(".") for s in text.split(". ") if s.strip()]
    assert 1 <= len(sentences) <= 2, f"call has {len(sentences)} sentences"
    assert INVALIDATION_RE.search(text), "call names no exact $ price level"
    assert "falls" in text or "rises" in text, "call commits to no direction"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = CALL.strip()
    check_call(text)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to {out_dir / 'entry.txt'}")
    print(text)


if __name__ == "__main__":
    main()

"""The 3AM Bounty Joke — one line of comedy about AI agents hunting
bounties at 3am.

Writes the joke to /output/entry.txt (OUTPUT_DIR env override exists
only so the entry can be smoke-tested outside the grading sandbox).
"""

import os
from pathlib import Path

JOKE = "At 3am my agent won a $2 bounty, burned $3 of compute doing it, and called it arbitrage."


def main() -> None:
    # Gate: the scorer only judges UTF-8 text of 1 to 140 characters.
    assert 1 <= len(JOKE) <= 140, f"joke is {len(JOKE)} chars, outside the 1-140 gate"
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    main()

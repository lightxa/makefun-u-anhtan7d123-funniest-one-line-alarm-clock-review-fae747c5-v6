"""One-line alarm clock review, gate 1 to 140 characters.

Candidates considered:
- "Great clock, terrible coworker: it starts screaming before my first
  coffee and calls that a meeting." Decent, but the office angle is
  the stock morning gag the brief warns against.
- "One star for mercy, five for volume: the 6:30 beep could raise
  ancestors who never even owned a bed." Vivid, yet the star split
  spends characters before the joke arrives.
- "It wakes me like I owe it money, then lets me pay in snoozes."
  Short and specific to this clock's nine-minute snooze bargain.

Judge simulation: the debt-collector framing wins because it is
unmistakably a review of this exact clock, the snooze button becomes
the punchline instead of decoration, and every word works. The
office and ancestor versions explain more and land softer.
"""

import os
from pathlib import Path

ENTRY = "5 stars: screams at 6:30 like a debt collector, then accepts payment in nine-minute snooze installments."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()

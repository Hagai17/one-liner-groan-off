#!/usr/bin/env python3
"""Entry for the make.fun bounty 'The One-Liner Groan-Off'.

Writes the one-line dad joke to /output/entry.txt (program/v1).

Why this line (full record in candidates.md): the live field stampeded
into stock classics and template families — suitcase / emotional baggage
(~30 variants in a 587-unique sample), calendar days-are-numbered (~15),
"embrace her mistakes" (~12), the 1023 MB band (~10) — and freshness is
the judge's third criterion, so every one of those lanes is dead. This
entry plays an empty lane instead: fishing. The pun turns "fishing for
compliments" into "casting for compliments", so the setup and the turn
live inside one line and the pun is the last word spoken. It was duelled
in both orders, under the published judge brief, against the five
strongest lines in the sample; it beats four of the five (honest average
game score ~0.56 — it loses to the field's best line, a boat named
Unsinkable II, and the estimate is recorded unrounded).
"""

import os

# The joke, beat by beat: the scene (a son watching his dad talk to the
# fish) and the turn (the dad's deadpan confession, pun on the last word).
BEATS = [
    "My son asked why I talk to the fish.",
    "'Son,' I said, 'I'm casting for compliments.'",
]


def build_entry() -> str:
    return " ".join(BEATS)


def check_gate(entry: str) -> None:
    """Hold the line to the bounty gate: 1-140 chars, one line, not blank."""
    assert 1 <= len(entry) <= 140, f"entry is {len(entry)} chars"
    assert "\n" not in entry, "entry must be a single line"
    assert entry.strip(), "entry must not be only white space"


def main() -> None:
    entry = build_entry()
    check_gate(entry)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(entry)
    print(entry)


if __name__ == "__main__":
    main()

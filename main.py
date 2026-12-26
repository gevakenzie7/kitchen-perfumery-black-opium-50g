#!/usr/bin/env python3
"""Kitchen Perfumery: inspired-by Black Opium recipe for make.fun.

A complete 50 g bench recipe: whole grams that sum exactly, coffee and
vanilla leading, cumulative scale checkpoints, a 10-day maceration and a
24-hour patch test, all inside the 1000-character cap.
"""

import os

ENTRY = """50 g Black Opium: Coffee 8 g, Vanilla 7 g, 10-Day Macerate
Weigh cosmetic-grade fragrance oils into a clean amber bottle:
black coffee 8 g, vanilla 7 g, jasmine 2 g, orange blossom 2 g, pear 1 g, pink pepper 1 g, patchouli 2 g, cedar 2 g, perfumer alcohol 25 g.
Check: 8+7+2+2+1+1+2+2+25 = 50 g.
1. Base first: cedar, patchouli, then vanilla; swirl 30 seconds. Scale checkpoint: 11 g.
2. Heart: add coffee, jasmine and orange blossom; swirl until clear. Checkpoint: 23 g. The coffee stays dark and bitter, vanilla rounds it without turning dessert-sweet, and both florals stay behind them.
3. Top: add pear and pink pepper for a bright lift, then pour in the alcohol slowly. Checkpoint: 25 g before alcohol, 50 g finished.
4. Cap, shake 1 minute, macerate 10 days in a dark cupboard, shaking once daily. Cure 2 more days, then filter into a spray bottle if cloudy.
Patch test: 1 spray on the inner elbow, wait 24 hours; stop if red or itchy. Keep from eyes and broken skin; flammable."""

MAX_CHARS = 1000
GRAMS = (8, 7, 2, 2, 1, 1, 2, 2, 25)


def validate(entry: str) -> None:
    """Hard gate: cap, exact 50 g sum, leading pair, times, checkpoints."""
    assert 950 <= len(entry) <= MAX_CHARS, f"{len(entry)} chars, cap {MAX_CHARS}"
    assert sum(GRAMS) == 50, "ingredients must total exactly 50 g"
    for key in (
        "black coffee 8 g",
        "vanilla 7 g",
        "8+7+2+2+1+1+2+2+25 = 50 g",
        "checkpoint: 11 g",
        "Checkpoint: 23 g",
        "50 g finished",
        "macerate 10 days",
        "wait 24 hours",
    ):
        assert key in entry, f"missing required key: {key}"
    for note in ("jasmine", "orange blossom", "pear", "pink pepper",
                 "patchouli", "cedar"):
        assert note in entry, f"missing note: {note}"
    assert "28" not in entry, "no 28-day wait"
    assert entry.index("coffee 8 g") < entry.index("jasmine"), "coffee leads"


def main() -> None:
    validate(ENTRY)
    output_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"{len(ENTRY)}/{MAX_CHARS} characters, "
          f"{len(ENTRY.encode('utf-8'))} bytes -> {path}")
    print(ENTRY)


if __name__ == "__main__":
    main()

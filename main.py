#!/usr/bin/env python3
"""Midnight Pantry Rescue: chili-peanut noodles from shelf staples only.

Writes one recipe card (600-950 characters) to entry.txt in the output
directory named by MAKEFUN_OUTPUT_DIR, defaulting to /output.
Pure standard library, deterministic, no network, no clock, no randomness.
"""

import os
import stat
from pathlib import Path

TITLE = "MIDNIGHT CHILI-PEANUT NOODLES"

# The sauce ratio is the whole trick, so it gets named constants instead
# of hiding inside a paragraph: peanut butter : soy sauce : vinegar : sugar.
SAUCE_RATIO = (6, 3, 2, 1)
SAUCE_PARTS = (
    "6 tbsp peanut butter",
    "3 tbsp soy sauce",
    "2 tbsp black/rice vinegar",
    "1 tbsp sugar",
)
PANTRY_EXTRAS = (
    "1 tbsp chili crisp",
    "1 tsp sesame oil",
    "2 cloves garlic, grated",
    "1/2 tsp ground Sichuan pepper (optional)",
)
NOODLE_LINE = "200 g dried wheat noodles; 1 egg; 2 spring onions, sliced; crushed peanuts to finish."


def ratio_label() -> str:
    """Render the sauce ratio the way a cook can memorise it at 1 a.m."""
    return ":".join(str(part) for part in SAUCE_RATIO)


def sauce_sentence() -> str:
    """One sentence carrying every sauce quantity, ratio first."""
    joined = ", ".join(SAUCE_PARTS + PANTRY_EXTRAS)
    return f"Sauce ({ratio_label()}): whisk {joined} in the serving bowl."


def method_steps() -> list[str]:
    """Timed, heat-specific steps; the egg fries while the noodles boil."""
    return [
        "1. Boil noodles in salted water 1 minute shy of packet time; "
        "reserve 250 ml starchy cooking water, then drain.",
        "2. Meanwhile fry the egg in 1 tbsp oil, high heat, 90 seconds, "
        "until edges are lacy-crisp and the yolk still runny.",
        "3. Drop hot noodles onto the sauce with 3 tbsp cooking water; "
        "toss 30 seconds off the heat until glossy.",
        "4. Top with egg, spring onions, peanuts; break the yolk over "
        "everything and eat at once.",
    ]


def pro_tip() -> str:
    """The single rescue move that keeps peanut sauce silky, not seized."""
    return (
        "Pro tip: if the sauce clumps, never add more oil - whisk in hot "
        "noodle water 1 tsp at a time; its starch re-emulsifies the peanut "
        "butter into a silk that clings instead of pooling."
    )


def build_card() -> str:
    """Assemble the card and hold it inside the 600-950 character gate."""
    lines = [TITLE, sauce_sentence(), NOODLE_LINE, *method_steps(), pro_tip()]
    card = "\n".join(lines)
    if not 600 <= len(card) <= 950:
        raise ValueError(f"card is {len(card)} chars, gate is 600-950")
    return card


def output_path() -> Path:
    """The harness sets MAKEFUN_OUTPUT_DIR; local runs can override it too."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def write_entry() -> Path:
    """Write the card as UTF-8 with predictable, readable permissions."""
    destination = output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(build_card(), encoding="utf-8")
    destination.chmod(stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return destination


def main() -> None:
    written = write_entry()
    print(f"wrote {written} ({len(build_card())} characters)")


if __name__ == "__main__":
    main()

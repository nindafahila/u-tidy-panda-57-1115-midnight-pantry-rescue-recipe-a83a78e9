"""Midnight Pantry Rescue Recipe Cards entry (Python 3, standard library only).

Writes one fixed recipe card to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt outside the grader). The gate takes UTF-8 text
of 1 to 1000 characters; the card below is 943 characters across 8 lines,
inside the brief's 600-950 range. Deterministic: every run writes the same
bytes, with no trailing newline added beyond the card itself.

The dish: chili-peanut noodles with a crisp fried egg, built only from
cupboard staples. The sauce ratio is stated exactly (6:3:2:1), every step
carries a quantity, heat or timing, and the pro tip solves the one real
failure mode of peanut sauce -- seizing into paste -- with starchy noodle
water instead of oil.
"""

import os

CARD = "\n".join(
    [
        "MIDNIGHT CHILI-PEANUT NOODLES — silky, salty-sour, chili-warm; 1 bowl, 10 min",
        "Needs: 85g instant noodles/spaghetti; 1 egg; 1 tsp oil; 2 tbsp peas (optional).",
        "Sauce 6:3:2:1 — 2 tbsp peanut butter, 1 tbsp soy sauce, 2 tsp rice/black vinegar, 1 tsp sugar, plus 1-2 tsp chili oil/flakes, 1 garlic clove, grated (or 1/4 tsp powder); pinch salt if unsalted.",
        "1. Boil noodles in 750ml water till just tender (instant 3 min; spaghetti 1 min under packet), peas in last 60 sec. Save 120ml water; drain.",
        "2. In eating bowl, whisk sauce with 3 tbsp hot noodle water till pourable like double cream.",
        "3. Fry egg in oil, medium-high, 2 min: crisp edges, runny yolk.",
        "4. Noodles into bowl; toss 30 sec till glossy, loosening with noodle water by the tsp. Top with egg; break yolk through as you eat.",
        "Pro tip: sauce seized into stiff paste? Never add oil — whisk in hot noodle water 1 tsp at a time. Its starch re-emulsifies it into silk that clings, not clumps.",
    ]
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(CARD)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

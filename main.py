"""One Pan, One Perfect Omelette: a complete recipe in one text.

Writes the entry to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Gate: 1 to 1000 characters. Complete recipe: exact amounts, step by step
cooking with times and heat, two variations, three tips.
"""

import os

ENTRY = (
    "One-Pan Perfect Omelette, serves 1. Eggs: 3 large eggs, 1 tbsp butter, "
    "2 tbsp grated cheddar, 2 tbsp diced ham, 1 tbsp chopped chives, salt and pepper. "
    "Beat the eggs with a pinch of salt until just mixed. Melt the butter in an 8-inch "
    "pan over medium heat until foaming. Pour in the eggs, stir gently with a spatula "
    "for 30 seconds, then leave to set for 1 minute. Scatter the cheddar and ham over "
    "one half, fold the other half over, slide onto a plate. Variations: swap the ham "
    "for mushrooms sauteed 2 minutes; add smoked paprika and feta for a Spanish turn. "
    "Tips: keep the heat medium, high heat makes rubber; pull it off just before it "
    "looks done, it finishes on the plate; warm the plate first so the cheese stays melted."
)

assert ENTRY.strip() and len(ENTRY) <= 1000
# Timing note: 30 seconds stirring plus 1 minute setting is what keeps it soft.


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()

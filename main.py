#!/usr/bin/env python3
"""One Pan, One Perfect Omelette.

Writes one complete omelette recipe as plain text to /output/entry.txt
(1-1000 characters, UTF-8), the whole entry for the make.fun bounty
"One Pan, One Perfect Omelette". Stdlib only, fully deterministic:
the same text is written on every run.
"""

import os

RECIPE = """GOLDEN 3-EGG OMELETTE -- one pan, 6 minutes

BEAT 3 large eggs with 1 tbsp cold water, 1/4 tsp salt and a pinch of black pepper; whisk 20 seconds until blended, no foam.
MELT 1 tbsp butter in an 8-inch nonstick pan over medium heat until foaming and nutty, about 30 seconds. Add 2 tbsp grated Gruyere and 2 tbsp diced ham, pour in the eggs, stir gently 20 seconds.
SET Rest 40 seconds, then tilt the pan and lift the edges so runny egg flows under. When the top is just glossy, about 30 seconds more, fold in thirds and slide onto a warm plate.
VARIATIONS 1) Kimchi-cheddar: swap the Gruyere for 2 tbsp sharp cheddar and 2 tbsp chopped kimchi, drained. 2) Smoky chorizo-potato: swap the ham for 2 tbsp diced chorizo and 2 tbsp diced cooked potato.
TIPS 1) Cold water turns to steam, so the eggs stay fluffy instead of drying out. 2) Take the pan off the heat while the top is still glossy; carryover heat finishes it. 3) Keep it at medium heat and never let the butter brown: golden, never rubbery.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()

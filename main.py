#!/usr/bin/env python3
"""Fridge Raid Breakfast: write one 10-minute, high-protein student recipe.

Writes the recipe text to /output/entry.txt (the path the make.fun
program/v1 harness grades). Stdlib only, no network, no input files.
"""

import os

RECIPE = """Sunrise Pan: Cheesy Spinach Eggs on Crunchy Toast

One pan, 10 minutes, ~26g protein: soft scrambled eggs folded with spinach and melted cheddar, piled on pan-crisped toast.

Ingredients (1 serving):
- 2 large eggs
- 1 thick slice of bread
- 30g grated cheddar
- 50g frozen spinach
- 2 tbsp Greek yogurt
- 1 tsp butter or oil
- Salt, pepper and a pinch of chilli flakes

Steps:
1. Melt butter in a pan over medium heat; toast the bread in it, 1 minute each side, then set aside.
2. Add the spinach and a pinch of salt; cook 2 minutes until wilted and dry.
3. Whisk the eggs with the yogurt, pepper and half the cheddar.
4. Pour into the pan and stir gently for 2 minutes, until soft curds form and the eggs are just set.
5. Scatter the rest of the cheddar, cover 30 seconds to melt, then pile onto the toast and finish with chilli flakes.

Protein: ~26g per serving (eggs 12g, cheddar 7g, yogurt 3g, bread 4g)."""


def main() -> None:
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars, must be 1-1000"
    assert text.strip(), "entry must not be only whitespace"
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        # Local run without a writable /output: mirror the same file locally.
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    print(f"Wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()

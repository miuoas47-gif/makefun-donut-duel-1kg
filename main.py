#!/usr/bin/env python3
"""Donut Duel: The 1 kg High-Protein Recipe.

Writes one complete donut recipe for 1 kg of high-protein flour to
/output/entry.txt. Deterministic: no arguments, no randomness, no network,
no clock; the same bytes are written on every run. Exits 0.
"""

import os

RECIPE = (
    "1 KG HIGH-PROTEIN DONUTS (makes about 24)\n"
    "Flour 1000 g high-protein; warm milk 480 ml; sugar 120 g; instant yeast 12 g; "
    "salt 15 g; eggs 2 (about 100 g); soft butter 80 g.\n"
    "Mix flour, yeast, sugar and salt. Add milk and eggs; knead 10 minutes until "
    "smooth, then knead in the butter for 3 minutes. Cover and rest 15 minutes so "
    "the strong flour relaxes. Proof 60-90 minutes until doubled.\n"
    "Roll 1.5 cm thick, cut 8 cm rings, proof 30-40 minutes until puffy.\n"
    "Fry at 170-175 C, 60-90 seconds a side, until deep golden. Drain on a rack.\n"
    "TOPPINGS: (1) Vanilla glaze: 200 g icing sugar, 3 tbsp milk, 1 tsp vanilla. "
    "(2) Cinnamon sugar: 100 g sugar, 2 tsp cinnamon; toss warm donuts in it.\n"
    "TIPS: (1) Keep the oil at 170-175 C; cooler oil soaks in and makes donuts "
    "greasy. (2) Never over-proof: puffy, not collapsed, or they deflate in the "
    "oil. (3) Handle the dough gently after its rest so the strong flour stays "
    "soft, not tough.\n"
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    # Gate from the competition rules: /output/entry.txt must be UTF-8 text
    # of 1 to 1000 characters, not only white space.
    assert 1 <= len(RECIPE) <= 1000, len(RECIPE)
    assert RECIPE.strip(), "recipe must not be only white space"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    print(RECIPE, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Donut Duel: write the 1 kg high-protein donut recipe to /output/entry.txt.

Stdlib only, no network, deterministic. The recipe is one fixed text
(Zona Resep base: 1 kg high-protein flour in grams, plus Abah Geboy's
10-minute yeast activation and add-flour-little-by-little tips),
999 characters of plain ASCII, written with no trailing newline.
"""

import os

RECIPE = (
    "1 KG HIGH-PROTEIN DONUTS (47)\n"
    "1000g high-protein flour, 11g instant yeast, 4g bread improver (optional), 120g sugar, 40g milk powder, 2 eggs + water to 580g, 120g butter, 12g salt.\n"
    "1. Stir yeast into 100ml lukewarm water (of 580g) + pinch of sugar; rest 10 min to foam. No foam = dead yeast, start over.\n"
    "2. Mix flour, sugar, milk powder; add eggs, remaining cold water, foamy yeast. Knead 4 min, add butter, salt; knead 10-12 min to windowpane (stretch thin, no tear).\n"
    "3. Rest 30 min covered. Shape 40g rings; proof 45-60 min to double.\n"
    "4. Fry 170-180C, 60-90 sec a side, flip ONCE, golden, white ring. Drain on rack.\n"
    "Toppings: (1) Chocolate glaze: melt 150g dark chocolate + 1 tbsp butter, dip cooled donuts, sprinkle. (2) Snow sugar: roll warm donuts in icing sugar + milk powder.\n"
    "Tips: Not greasy: 170-180C, flip once; cool oil soaks in. Full rise: proof until doubled; under-proofed = dense, over-proofed collapses. Stay soft: windowpane + add flour little by little; extra flour = tough donuts."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = RECIPE
    if not 1 <= len(text) <= 1000:
        raise SystemExit(f"recipe length {len(text)} out of the 1-1000 range")
    if not text.strip():
        raise SystemExit("recipe is blank")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {path}: {len(text)} characters")


if __name__ == "__main__":
    main()

"""Write the donut recipe to bet a reputation on.

Deterministic, standard library only: no network, no files read, no clock.
Writes exactly one recipe of 506 characters to <output>/entry.txt with
no trailing newline.
"""

import os
from pathlib import Path

LINE = (
    "BROWN BUTTER GLAZED DONUTS\n"
    "Dough: 500g bread flour, 7g instant yeast, 60g sugar, 8g salt, 2 eggs, "
    "180ml warm milk, 60g soft butter.\n"
    "1. Mix flour, yeast, sugar, salt. Add eggs and milk, knead 8 min until "
    "smooth. Knead in butter, 2 min.\n"
    "2. Cover, rise 1 hour until doubled.\n"
    "3. Roll 1.5cm thick, cut 8cm rings, rest 30 min.\n"
    "4. Fry in oil at 175C, 1 min per side, until golden. Drain.\n"
    "5. Glaze: melt 60g butter until nutty brown, whisk in 150g icing "
    "sugar and 2 tbsp milk. Dip warm donuts, sprinkle flaky salt."
)

# The sealed gate accepts 1 to 1000 characters. Fail loudly here rather
# than shipping a recipe the gate would refuse. The recipe is 506
# characters: exact dough amounts, five ordered steps with times and the
# 175C fry temperature, and a brown butter glaze with exact amounts.
if not 1 <= len(LINE) <= 1000:
    raise ValueError(f"entry recipe is {len(LINE)} characters, must be 1-1000")


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

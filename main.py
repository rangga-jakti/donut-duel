"""Tangzhong calamansi donuts, recipe entry of 681 characters.

Writes the recipe to entry.txt inside MAKEFUN_OUTPUT_DIR
(or /output when the variable is unset), with no trailing newline.
"""

import os
from pathlib import Path

TEXT = """TANGZHONG CALAMANSI DONUTS (12 rings)
Roux: whisk 25g bread flour with 125g whole milk to 65C until pudding-thick; chill to 25C so it cannot kill the yeast.
Dough: 475g bread flour, 60g sugar, 9g fine salt, 7g instant yeast, 2 cold yolks, 140g milk, all the roux. Knead 8 min; work in 60g soft butter until windowpane. Rise 1 hour, roll 1.5cm, stamp 8cm rings, proof 35 min until puffy.
Fry in neutral oil at 175C, 65 seconds a side, one flip only. Gelatinized starch locks moisture in the crumb and blocks oil soak, so the rings stay custardy on day two.
Glaze: 160g icing sugar, 35g fresh calamansi juice, 1 tsp zest, pinch of salt. Dip warm; sharp citrus cuts the fry fat clean."""

if not 1 <= len(TEXT) <= 1000:
    raise ValueError(f"recipe is {len(TEXT)} characters, must be 1-1000")


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()

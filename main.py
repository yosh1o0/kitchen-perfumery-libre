"""Write an inspired-by Libre kitchen perfume recipe to entry.txt."""

import os
from pathlib import Path

RECIPE = """Kitchen Perfumery: Inspired-by Libre (30 g bottle, original blend)
Top: 1.2 g lavender oil, 0.8 g mandarin oil, 0.3 g blackcurrant bud
absolute (10%), 0.5 g petitgrain oil
Heart: 1.0 g lavender oil, 0.7 g orange blossom absolute (10%),
0.4 g jasmine absolute (10%)
Base: 0.6 g vanilla extract, 0.5 g cedarwood oil, 0.4 g musk accord,
0.2 g amber accord
Carrier: 23.4 g perfumer's alcohol
1. Weigh base oils into a dark glass bottle, then heart, then top;
heaviest notes anchor the blend.
2. Add alcohol, cap, roll gently 30 seconds - do not shake hard.
3. Macerate 14 days in a cool dark cupboard, rolling daily; lavender
softens, vanilla rounds out in week two.
4. Rest 2 days, decant to a spray bottle.
Safety: patch-test inner wrist, wait 24 h; stop if it itches. Keep
from flames.
"""


def main() -> None:
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()

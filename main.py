"""Kitchen Perfumery entry: inspired-by Bleu de Chanel DIY perfume recipe.

Writes one short recipe text to /output/entry.txt for the make.fun judge.
Formula design (30.0 g batch, 15% fragrance load):
  Top   lemon 0.8 g + mint 0.3 g          = 1.1 g  (bright citrus-mint opening)
  Heart grapefruit 0.7 g + ginger 0.4 g   = 1.1 g  (fresh, warm middle)
  Base  cedarwood 1.0 g + sandalwood 0.8 g + incense 0.5 g = 2.3 g (woody anchor)
  Oils total 4.5 g; perfumer's alcohol 25.5 g; batch total 30.0 g.
Every weight is a multiple of 0.1 g, so a normal kitchen scale can measure it.
Mint and ginger stay small because both turn harsh when overdosed, while the
base is just over half the oils so the scent still smells woody after the
citrus top fades, the way the inspiration does.
"""

import os

ENTRY_PART_1 = """Blue Kitchen Perfume (30 g, inspired by Bleu de Chanel)
Top: lemon oil 0.8 g, mint oil 0.3 g.
Heart: grapefruit oil 0.7 g, ginger oil 0.4 g.
Base: cedarwood oil 1.0 g, sandalwood oil 0.8 g, incense oil 0.5 g.
Plus perfumer's alcohol 25.5 g. Oils total 4.5 g (15%); batch total 30.0 g.
"""

ENTRY_PART_2 = """1. Put a clean dark glass bottle on a kitchen scale. Add the base oils first, then the heart, then the top, zeroing the scale between each one.
2. Add the alcohol, cap the bottle, and shake 30 seconds until clear.
3. Macerate 14 days in a cool, dark cupboard, shaking gently once a day for the first week. Rest 2 more days, then spray.
Safety: patch-test first - dab a little on your inner arm, wait 24 hours, and do not use it if the skin itches or reddens; keep off broken skin and out of eyes.
"""

ENTRY = ENTRY_PART_1 + ENTRY_PART_2


def main() -> None:
    """Write the recipe to /output/entry.txt, creating the folder if needed."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()

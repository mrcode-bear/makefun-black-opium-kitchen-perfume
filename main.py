"""Kitchen Perfumery: an original inspired-by Black Opium recipe.

One short DIY perfume recipe for a single small bottle, every
ingredient in grams, with mixing, maceration and a patch-test note.
The program writes the recipe text to /output/entry.txt.

Revision: rechecked that every public note (coffee, vanilla, jasmine,
orange blossom, pear, pink pepper, patchouli, cedar) appears with a
gram amount and that the amounts sum to a single 10 g bottle.
"""

import os

ENTRY = """Black Opium-inspired kitchen perfume, one 10 g bottle (original blend)
Top: pear accord 0.20 g, pink pepper oil 0.10 g.
Heart: black coffee absolute 0.45 g, jasmine absolute 0.25 g, orange blossom absolute 0.20 g.
Base: vanilla absolute 0.55 g, patchouli oil 0.25 g, cedarwood oil 0.20 g.
Carrier: perfumer's ethanol 7.80 g.
Method: weigh the base into a clean glass vial, stir in the heart, then the top. Add the ethanol slowly, cap, and shake 30 seconds. Macerate in a dark cupboard 14 days, shaking daily; rest 2 days, then decant into a spray bottle.
Safety: patch-test one drop on the inner elbow and wait 24 hours before wearing; stop if irritation occurs. Keep away from eyes and flames."""

assert 1 <= len(ENTRY) <= 1000, len(ENTRY)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

"""Kitchen Perfumery entry: a Bleu de Chanel-inspired DIY perfume recipe.

Writes one short recipe (under the 800-character gate) to /output/entry.txt.
The formula is a 20.0 g bottle at 15% fragrance oils: a bright citrus-mint
top, a grapefruit-ginger heart, and a cedarwood-sandalwood-incense base
that anchors the blend through maceration.
"""

import os

RECIPE = """Bleu Kitchen No. 1 (20 g bottle)
Weigh into a dark bottle on a 0.1 g scale:
Top: lemon oil 0.6 g, mint oil 0.3 g.
Heart: grapefruit oil 0.6 g, ginger oil 0.3 g.
Base: cedarwood oil 0.6 g, sandalwood oil 0.4 g, incense oil 0.2 g.
Oils total 3.0 g. Add 17.0 g perfumer's alcohol (20.0 g total).
Mix: add base oils first, then heart, then top; swirl 30 seconds, add the alcohol, cap and shake gently 1 minute.
Macerate 14 days in a cool, dark cupboard, shaking gently daily for the first week. If cloudy, rest 2 more days, pour through a coffee filter into a spray bottle, rest 1 day more.
Patch test: dab a little on your inner elbow, wait 24 hours; skip it if it itches or reddens, and keep sprayed skin out of strong sun that day. Keep from eyes and flames.
"""


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(RECIPE)


if __name__ == "__main__":
    main()

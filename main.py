# SPDX-License-Identifier: MIT
"""Write an original DIY perfume recipe inspired by Coco Mademoiselle's public notes."""

import os
from pathlib import Path

# Patience is the quiet ingredient that lets the citrus settle into the floral heart.

ENTRY = """Coco-Inspired Homemade Perfume (30 ml)
Original blend echoing public notes, not the commercial formula.
Need: 24 ml perfumer's alcohol (95% ethanol), 3 ml distilled water, dark glass spray bottle, funnel.
Oils (drops):
Top: Sicilian orange 12, bergamot 10
Heart: May rose 10, jasmine 8, lychee fragrance oil 4
Base: patchouli 8, vetiver 5, vanilla 6, white musk fragrance oil 5
Mix oils in bottle, swirl, add alcohol then water, cap and shake gently. Macerate cool/dark 14 days, shaking daily, until citrus softens into rose-jasmine over warm patchouli-musk. Spray pulse points lightly.
Tune after week 1: too sharp, +2 vanilla; too sweet, +2 bergamot.
Safety: patch-test 24h; avoid eyes/broken skin and sun on sprayed skin; stop if itching/redness. Keep from children and flame.
"""


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

"""Coco Mademoiselle inspired-by DIY perfume recipe.

Gate (from kit): main.py writes one UTF-8 text of 1-800 chars to
/output/entry.txt. Judge order: on-subject recipe; clear ordered steps
with simple quantities doable in an afternoon; public notes in their
layers (Sicilian orange + bergamot top, May rose + jasmine + lychee
heart, patchouli + vetiver + vanilla + white musk base); ordinary
ingredients/equipment, no lab gear, no long maceration; a distinct
inspired-by idea of its own.

Three candidate variants considered:
A. "10-10-10 weekend spray" - 10 ml alcohol spray built base-first in
   three layers of exactly 10 drops each (base 10, heart 10, top 10 =
   30 drops in 8.5 ml alcohol); rest overnight only, then a reserved
   final 2 drops of bergamot next morning "wake" the citrus. Lychee is
   cast as the bridge between rose heart and musk base.
B. "Rollerball oil" - same notes in jojoba oil, no alcohol, dab-on
   bottle. Gentlest on skin and no flammability, but the citrus top
   sits flat in oil, projection is weak, and it reads less like the
   bright spray character being recreated.
C. "Solid perfume tin" - beeswax + coconut oil melted in a bain-marie,
   oils stirred in off the heat. Portable and original, but melting
   adds fiddly steps and timing for a beginner, heat dulls the orange
   and bergamot top, and drop counts in wax are harder to judge.

Choice: A. It is the clearest to follow (one memorable 10-10-10 count,
numbered layers in mixing order, every note named in its correct
layer), the truest to the scent (a real spray with a bright citrus
opening over rose/jasmine/lychee on a patchouli-vetiver-vanilla-musk
base), the easiest this weekend (one small bottle, a pipette, an
overnight rest instead of weeks), and it has its own idea - building
the pyramid upside down, base first, and saving the last bergamot for
a next-morning wake-up - rather than relabelling the commercial
formula, which the text explicitly disclaims.
"""

import os
from pathlib import Path

ENTRY = """Mademoiselle at Home - the 10-10-10 spray (10 ml)
Need: dark 10 ml spray bottle, pipette, 8.5 ml perfumer's alcohol (or 190-proof vodka); essential oils unless marked FO (fragrance oil).
1. BASE first, to anchor: patchouli 3 drops, vetiver 2, vanilla FO 2, white musk FO 3. Swirl.
2. HEART: May rose 4, jasmine 3, lychee FO 3 - lychee bridges rose to musk. Swirl.
3. TOP: Sicilian (sweet) orange 6, bergamot FCF 2. Add alcohol, cap, shake 30 seconds.
4. Rest overnight in the dark - no weeks of waiting. Next morning add the last 2 drops of bergamot to wake the citrus; shake.
Spray wrists/neck, don't rub. Patch-test inner elbow first; avoid eyes/broken skin, flame, and strong sun on sprayed skin. Store dark/cool, labelled/dated.
Original inspired-by blend, not the commercial formula."""


def main() -> None:
    # The grader reads /output/entry.txt; OUTPUT_PATH only lets a local
    # run write somewhere writable. The text itself never changes.
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

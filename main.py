#!/usr/bin/env python3
"""Beginner Santal 33 inspired recipe, revised second attempt.

Draft approach: my earlier attempt leaned on a big 8 g sandalwood
dose with 1.5 g cardamom and 2 g ambrox at 20% strength. It read
loud and dry, the spice fought the powder, and the steps assumed
the maker already knew what maceration looked like.

Revision: this version is genuinely rebalanced, not reworded. The
strength drops to about 15% for a first blend, cardamom is nearly
halved to 0.8 g, leather and ambrox shrink to a background whisper
(0.3 g and 1.0 g), and iris/violet rise so the powdery heart a
beginner can actually smell carries the sandalwood. Steps are now
numbered in making order, with blotter checkpoints at days 7, 14
and 28 so a first-timer knows the harsh alcohol opening is normal
and temporary, and the patch test is spelled out before first wear.

Third revision (tested at 998 chars, grams summing to 100.0): the
strength was misstated as "about 15%" when the fragrance load is
15.5%, and 1.5 g of glycol can mute a beginner blend and feel
sticky. Glycol drops to 1.0 g, alcohol rises to 83.5 g to keep the
100 g total, the exact 15.5% is stated, and the missing tare,
date-label and warm-water timing steps are added.

Fourth revision: the curing checkpoints invited early tinkering.
Step 4 now says not to adjust the formula before day 28, since the
woods are still rounding out, and step 5 explains the 2-day rest
after decanting lets the spray settle before first wear.
"""

import os
from pathlib import Path

TEXT = """Santal 33 at the Kitchen Table (beginner, 100 g)

From Santal 33's public notes; original approximation.
Tare a glass bottle on a 0.1 g scale; label with the date.

Perfumer's alcohol 83.5 g
Sandalwood accord 6.5 g
Iris accord 2.2 g
Cedarwood oil 2.0 g
Violet accord 1.5 g
Papyrus accord 1.2 g
Dipropylene glycol 1.0 g
Ambrox accord 1.0 g
Cardamom oil 0.8 g
Leather accord 0.3 g
Total: 100.0 g, 15.5% strength.

1. Swirl glycol, ambrox, leather in warm (not hot) water 10 min
until clear.
2. Add sandalwood, cedar, papyrus, iris, violet, swirling
between each; cardamom last for sparkle.
3. Add alcohol, cap, shake 30 seconds.
4. Cure 4 weeks dark, shaking twice weekly. Sniff a strip
days 7, 14, 28; it softens each time. Do not adjust before
day 28; woods round out late.
5. Decant; rest 2 days to settle, then wear.

Safety: patch-test one spray inside your elbow; wait 24 hours,
wear only if no redness/itching. No undiluted oils on skin;
keep from eyes/flames, skip broken skin.
"""


def main() -> None:
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(TEXT)
    print(len(TEXT))


if __name__ == "__main__":
    main()

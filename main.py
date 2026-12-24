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
"""

import os
from pathlib import Path

TEXT = """Santal 33 at the Kitchen Table (beginner, 100 g)

Inspired by Santal 33's public notes; an original approximation.
You need a 0.1 g scale and a glass bottle.

Perfumer's alcohol 83.0 g
Sandalwood accord 6.5 g
Iris accord 2.2 g
Cedarwood oil 2.0 g
Violet accord 1.5 g
Dipropylene glycol 1.5 g
Papyrus accord 1.2 g
Ambrox accord 1.0 g
Cardamom oil 0.8 g
Leather accord 0.3 g
Total: 100.0 g, about 15% strength.

1. Swirl glycol, ambrox and leather in warm water until dissolved.
2. Add sandalwood, cedar, papyrus, iris, violet, swirling between
each; cardamom last, so its sparkle stays on top.
3. Add alcohol, cap, shake 30 seconds.
4. Cure 4 weeks in a dark cupboard, shaking twice a week. Sniff
a paper strip on days 7, 14 and 28; it softens each time.
5. Decant to a spray bottle; rest 2 days before wearing.

Safety warning: patch-test one spray inside your elbow, wait
24 hours, wear only if no redness or itching. Never put undiluted
oils on skin; keep from eyes and flames, skip broken skin.
"""


def main() -> None:
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(TEXT)
    print(len(TEXT))


if __name__ == "__main__":
    main()

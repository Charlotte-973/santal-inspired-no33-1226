#!/usr/bin/env python3
"""Write a concise Santal 33-inspired DIY fragrance formula to /output/entry.txt."""
import os

ENTRY = """SANTAL-INSPIRED No.33 — creamy sandalwood, green cardamom-violet, powdery iris, leather-smoke. 10 g concentrate.
TOP: cardamom EO 0.35 g; violet leaf abs. (10% in DPG) 0.20 g.
HEART: orris butter 0.30 g; beta-ionone (violet) 0.40 g; Hedione 0.70 g.
BASE: sandalwood EO (Australia) 3.00 g; Javanol 0.25 g; Ebanol 0.35 g; Atlas cedarwood EO 0.90 g; Iso E Super 1.80 g; ambroxan 0.50 g; Habanolide musk 1.00 g; isobutyl quinoline (10%, leather) 0.15 g; birch tar (1%, smoke) 0.10 g. Total 10.00 g.
METHOD: Weigh (0.01 g scale) base, heart, then top into glass—Javanol/birch tar are potent, do not exceed. Stir; rest sealed/dark 7 days. Dissolve ambroxan in part of 40 g perfumer's alcohol, add rest: 50 g, 20% EdP. Macerate cool/dark 3-4 weeks, shaking every few days. Chill overnight, coffee-filter if cloudy, bottle, rest 48 h.
PATCH TEST: One spray inside elbow, wait 24 h. Never apply neat concentrate. Flammable; avoid eyes/broken skin. Wash off/stop if redness/itching; check IFRA limits."""


def main() -> None:
    text = ENTRY + "\n"
    assert 1 <= len(text) <= 1000, len(text)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()

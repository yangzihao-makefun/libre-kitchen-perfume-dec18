#!/usr/bin/env python3
"""Kitchen perfumery, inspired by Libre.

Every ingredient in grams for one small bottle,
built on the published note pyramid with
lavender twice, because that doubling is the
signature. Mixing base, heart, then top and
resting fourteen days separates perfume from
scented alcohol; the patch test is stated
plainly because it still goes on skin.
"""

import os

LIMIT = 800  # gate cap for this bounty
RECIPE = """LIBRE-INSPIRED KITCHEN PERFUME, one 10ml bottle
Top: lavender oil 0.6g, mandarin oil 0.4g,
blackcurrant bud absolute 0.1g, petitgrain 0.2g.
Heart: lavender oil 0.5g, orange blossom absolute
0.3g, jasmine absolute 0.2g.
Base: musk (synthetic, cosmetic grade) 0.4g,
vanilla absolute 0.2g, cedarwood oil 0.3g.
Carrier: perfumer's alcohol 6.8g.
Mix base into alcohol first, then heart, then top,
swirling gently. Rest sealed in a dark cupboard
14 days, shaking every second day; the lavender
stops shouting around day ten. Decant, label with
the date. Safety: patch-test on the inner elbow
for 24 hours before wearing; keep away from eyes,
broken skin and open flame; not for children."""


def text():
    assert len(RECIPE) <= LIMIT
    return RECIPE


def main():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w") as handle:
        handle.write(text() + "\n")
    print(text())


if __name__ == "__main__":
    main()

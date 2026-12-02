#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake -- make.fun entry.

Writes a complete classic banana cake recipe built on one pound each
of flour, butter, sugar, eggs and very ripe bananas (every amount also
in grams), with mixing and baking steps, two variation ideas and three
fail-proof tips, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Deterministic: no network, no randomness, no clock. The text is 980
characters, inside the 1-1000 character gate; main() refuses to run
if a future edit pushes it outside that gate.
"""
import os

ENTRY_TEXT = "ONE POUND BANANA CAKE — the five-pound classic.\n\n1 lb (454 g) flour; 1 lb (454 g) butter, softened; 1 lb (454 g) sugar; 1 lb (454 g) eggs (about 9), beaten; 1 lb (454 g) very ripe bananas (about 4), mashed; 1 tsp baking powder; pinch of salt.\n\nHeat oven to 170°C (325°F). Line a 23 cm loaf tin. Cream butter and sugar 4 min until pale and fluffy. Beat in eggs a little at a time, then fold in bananas. Sift in flour, baking powder, salt; fold until just combined. Bake 60-70 min until deep gold and a skewer comes out clean. Cool 15 min, then turn out.\n\nMoist, buttery, tender golden crumb; banana warm and caramel-sweet in every bite.\n\nVARIATIONS: (1) Fold in 100 g dark chocolate chunks. (2) Swap half the sugar for brown sugar + 1 tsp cinnamon.\n\nTIPS: (1) Bananas must be black-spotted and soft — under-ripe fruit has no flavour. (2) Don't over-mix after adding flour, or the crumb turns tough. (3) If the top browns fast, tent with foil for the last 15 min so it rises evenly."
# Why this text: every one of the five pound ingredients is stated in
# pounds and grams (1 lb = 454 g); the method gives an oven temperature
# (170C / 325F), a pan (23 cm loaf tin), timings (cream 4 min, bake
# 60-70 min, cool 15 min) and a doneness sign (skewer comes out clean),
# so a first-time baker never has to guess. The two variations stay on
# the five-pound cake and differ from each other (chocolate chunks vs
# brown sugar + cinnamon). The three tips cover the three things the
# brief asks for: banana flavour (only black-spotted, soft bananas),
# a moist crumb (do not over-mix once the flour is in) and an even
# rise (foil tent if the top browns too fast).


def main():
    # Guard the brief's hard gate: the entry text must stay within
    # 1-1000 characters. Fail loudly here instead of silently
    # submitting an over-long entry after a future edit.
    if not 1 <= len(ENTRY_TEXT) <= 1000:
        raise SystemExit(
            f"ENTRY_TEXT is {len(ENTRY_TEXT)} characters, outside the 1-1000 gate"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)
    os.chmod(path, 0o644)
    print(ENTRY_TEXT)


if __name__ == "__main__":
    main()

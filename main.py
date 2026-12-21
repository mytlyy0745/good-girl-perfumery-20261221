import os

TEXT = """Good Girl, Inspired: Kitchen Perfumery (30g)
Original DIY blend inspired by Carolina Herrera Good Girl's public notes; not the original.

Weigh exactly (fragrance oils):
Perfumer's alcohol 24.0g
Top: Almond 0.6g | Coffee 0.9g
Heart: Tuberose 1.2g | Jasmine sambac 0.9g
Base: Tonka bean 0.9g | Cacao 0.6g | Vanilla 0.9g
Total 30.0g = 20% fragrance.

Method:
1. Wash/dry a glass beaker, spoon, funnel, 30ml spray bottle.
2. On a 0.1g scale, add alcohol, then oils in order above, checking the running total each time.
3. Stir gently 1 minute. Never heat.
4. Funnel into bottle, cap, label date/ingredients.

Macerate 14 days cool, dark, upright; swirl daily for 7. Coffee-almond softens into tuberose-jasmine over tonka, cacao, vanilla. Paper-test day 14; if harsh, rest 7 more days.

Safety: use oils within supplier/IFRA limits; work ventilated. Patch-test inside elbow 24 hours; stop if redness, itching or burning. External only; avoid eyes/broken skin. Keep from children, pets, flames."""


def main():
    assert 1 <= len(TEXT) <= 1000
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()

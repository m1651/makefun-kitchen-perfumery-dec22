import os

RECIPE = """Golden Hour — J'adore-inspired kitchen perfume (original blend, 10 ml spray)
38 drops (about 1.9 ml) plus carrier fills it; use perfumery fragrance oils.
Base: musk 3 drops, vanilla 2, cedar 1, blackberry 1.
Heart: jasmine 4 drops, lily-of-the-valley 3, tuberose 2, freesia 2, rose 2, orchid 1, plum 1, violet 1.
Top: pear 3 drops, melon 2, magnolia 2, peach 2, mandarin 3, bergamot 3.
Carrier: 8 ml perfumer's alcohol (or fractionated coconut oil, roll-on).
Method: With a pipette, put base drops in a clean 10 ml glass bottle, swirl, add heart drops, swirl again. Add top drops last, pour in carrier, cap, shake gently 30 seconds.
Rest in a dark cupboard 14 days, shaking daily and label/date it; florals soften, fruit turns luminous. Patch-test one drop on your inner wrist and wait 24 hours before wearing; stop if it itches or reddens, and keep away from flame."""

def main():
    out = os.environ.get("OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(RECIPE)

if __name__ == "__main__":
    main()

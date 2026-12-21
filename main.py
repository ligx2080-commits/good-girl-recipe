import os

RECIPE = """Good Girl-inspired kitchen perfume (10 g concentrate, ~15% in alcohol)
Use cosmetic-grade fragrance oils/aroma chemicals only, not food extracts.
Almond accord 1.2 g; coffee accord 1.0 g; tuberose accord 2.2 g;
jasmine sambac accord 1.8 g; tonka bean accord 1.6 g; cacao accord
0.9 g; vanilla accord 1.3 g. Total 10.0 g.
Method: Wear gloves/eye protection, ventilate, keep away from flame.
Weigh base notes first (tonka, cacao, vanilla), then florals
(tuberose, jasmine), then almond and coffee. Stir 2 minutes in clean
glass. Add 56.7 g perfumer's alcohol for ~15% strength, seal, shake.
Macerate/cure 21 days in a dark cupboard; shake daily for 7 days,
then rest. Optional: chill 24 h, paper-filter, bottle, rest 48 h.
Safety: Patch-test diluted perfume on inner elbow; wait 24 h. Stop if
redness/itching. Do not use on broken skin, face, children, or pets.
Check each supplier's IFRA/allergen limits; label date and ingredients.
This is an inspired-by home blend, not the original perfume."""

def main():
    assert 1 <= len(RECIPE) <= 1000, len(RECIPE)
    print(RECIPE)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(RECIPE + "\n")
    except OSError:
        pass

if __name__ == "__main__":
    main()

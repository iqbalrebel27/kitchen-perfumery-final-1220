#!/usr/bin/env python3
"""Kitchen Perfumery round 2: beginner Black Opium-inspired EDP.

Writes one plain-text recipe (<=1000 chars) to entry.txt.
Stdlib only, deterministic, never crashes on unwritable paths.
"""
import os
import re

RECIPE = """Black Opium-inspired beginner EDP 30ml 20%
25.00g: 5.00g compound+20.00g perfumer's alcohol SDA 40B (not rubbing). 0.01g scale; % compound/finished.
Coffee CO2 extract 1.25g 25/5.0%
Vanillin/ethyl vanillin crystals (vanilla) 0.75g+0.15g 18/3.6%
Jasmine absolute 0.60g 12/2.4%
Orange blossom absolute 0.50g 10/2.0%
Pear ethyl 2-methylbutyrate 0.25g+hexyl acetate 0.35g 12/2.4%
Pink pepper oil 0.15g 3/0.6%
Patchouli oil 0.50g 10/2.0%
Cedarwood oil (cedar) 0.50g 10/2.0%
1) Gloves, ventilate, no flame. Warm alcohol (water bath), stir vanillins clear, cool.
2) Add patchouli/cedarwood/coffee/absolutes/pear, pink pepper last; stir, funnel into dark 30ml spray, label date/allergens.
3) Macerate dark/cool 3-4 weeks; shake gently every 2-3 days for 2wk. Rest 48h, filter if cloudy.
4) Patch test 1 spray inner forearm, wait 24h; stop if red/itchy. Check finished % vs supplier IFRA Cat.4 (absolutes: linalool/benzyl benzoate). Flammable: no heat/children.
Coffee-vanilla leads, floral-pear sparkle.
"""

NOTES = ["coffee", "vanilla", "jasmine", "orange blossom", "pear",
         "pink pepper", "patchouli", "cedar"]
FORBIDDEN = ["bergamot", "lavender", "rose", "musk", "amber",
             "sandalwood", "citrus", "lemon", "grapefruit",
             "tuberose", "gardenia", "coconut", "chocolate",
             "caramel", "almond", "iris", "violet", "orchid"]
# coffee, vanillin, ethyl vanillin, jasmine, orange blossom,
# pear x2, pink pepper, patchouli, cedarwood
GRAMS = [1.25, 0.75, 0.15, 0.60, 0.50, 0.25, 0.35, 0.15, 0.50, 0.50]
COMPOUND_G = 5.00
ALCOHOL_G = 20.00
BATCH_G = 25.00


def check(text):
    assert 1 <= len(text) <= 1000, len(text)
    low = text.lower()
    for note in NOTES:
        assert note in low, note
    for bad in FORBIDDEN:
        assert not re.search(r"\b" + bad + r"\b", low), bad
    assert "patch test" in low and "macerate" in low
    assert "sda 40b" in low and "ifra cat.4" in low
    assert abs(sum(GRAMS) - COMPOUND_G) < 1e-9
    assert abs(COMPOUND_G + ALCOHOL_G - BATCH_G) < 1e-9
    assert abs(COMPOUND_G / BATCH_G - 0.20) < 1e-9  # 20% EDP
    assert min(GRAMS) >= 0.10  # weighable on a 0.01g scale
    # compound % sums to 100, finished % sums to 20
    assert abs(sum(g / COMPOUND_G * 100 for g in GRAMS) - 100.0) < 1e-9
    assert abs(sum(g / BATCH_G * 100 for g in GRAMS) - 20.0) < 1e-9
    for g in GRAMS:
        assert f"{g:.2f}g" in text, g


def candidates():
    seen, out = set(), []
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    paths = []
    if env:
        paths.append(os.path.join(env, "entry.txt"))
    paths += ["/output/entry.txt", os.path.join("output", "entry.txt")]
    for p in paths:
        if p not in seen:
            seen.add(p)
            out.append(p)
    return out


def main():
    check(RECIPE)
    written = []
    for path in candidates():
        try:
            folder = os.path.dirname(path)
            if folder:
                os.makedirs(folder, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(RECIPE)
            written.append(path)
        except Exception:
            continue
    print(f"entry.txt: {len(RECIPE)} chars -> {written or 'no writable path'}")


if __name__ == "__main__":
    main()

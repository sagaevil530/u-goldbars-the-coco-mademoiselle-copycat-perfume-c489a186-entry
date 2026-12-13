import os

ENTRY = """Mademoiselle at Dusk — a 10ml homemade perfume inspired by Coco Mademoiselle
You need: 10ml spray bottle, small funnel, 7.5ml perfumer's alcohol, essential oils, plus rose, lychee and white-musk fragrance oils (craft shop).
Top: 6 drops Sicilian (sweet) orange, 5 bergamot.
Heart: 5 drops May rose, 4 jasmine, 3 lychee.
Base: 3 drops patchouli, 2 vetiver, 5 vanilla, 5 white musk.
My twist — build it upside down, citrus last: 1. Add base, swirl. 2. Add heart, swirl. 3. Add top, holding back 2 orange drops, then alcohol. 4. Cap, shake 20 seconds. Wearable that afternoon; rest overnight in a dark cupboard, shake in the held-back orange, and it opens sparkling, blooms rosy, then settles warm and musky.
Patch-test first; keep from flames/eyes; use bergaptene-free bergamot in sun.
"""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()

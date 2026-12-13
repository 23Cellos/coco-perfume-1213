"""Write the Weekend Citrus-Rose Spritz recipe to /output/entry.txt."""

from pathlib import Path

ENTRY = """Weekend Citrus-Rose Spritz - inspired by Coco Mademoiselle, not identical (about 30 ml).
Kit: clean 40 ml glass screw-top spray bottle; perfume-grade oils only.
1 Carrier: 30 ml perfumer's alcohol (or 90-proof vodka).
2 Base first, swirl: patchouli oil 5 drops, vetiver oil 2 drops, vanilla oleoresin 4 drops, white musk oil 7 drops.
3 Heart, swirl: May rose oil 5 drops, jasmine oil 3 drops, lychee fragrance oil 2 drops.
4 Two-rest twist: cap, rest 12 hours dark, shake twice; patchouli mellows.
5 Top last: Sicilian orange oil 9 drops, bergamot FCF oil 7 drops (FCF: bergapten reduced); cap, shake.
6 Rest 12 hours dark, shake once. Patch-test 1 drop behind ear for 24 hours; do not use if red/itchy. Spray 1-2 sprays on wrists/neck. Keep away from eyes, broken skin, children, flames."""


def main() -> None:
    text = ENTRY + "\n"
    if not text.strip() or len(text) > 800:
        raise ValueError("entry must be 1 to 800 characters of non-whitespace text, final newline included")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()

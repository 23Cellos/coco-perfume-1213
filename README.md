[![make.fun · u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)
[![rank](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/23Cellos/coco-perfume-1213/rank.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)
[![reward](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/23Cellos/coco-perfume-1213/reward.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)

# Weekend Citrus-Rose Spritz

An original, inspired-by home perfume recipe in the spirit of Coco
Mademoiselle, built from its public notes: Sicilian orange and bergamot on
top, May rose, jasmine and lychee in the heart, and patchouli, vetiver,
vanilla and white musk at the base. It is not identical to the branded
perfume.

## The idea

The blend's own twist is its **two-rest method**. The patchouli-led base and
the rose heart are mixed into a 30 ml perfumer's-alcohol carrier and rested,
capped, for 12 hours; only then are the Sicilian orange and bergamot top
notes added, for a second 12-hour rest. Mellowing the patchouli before the
citrus goes in keeps the opening bright and the base dry and warm — a
distinct working method that needs no extra ingredient, no laboratory
equipment, and no weeks-long maceration. Everything is mixed directly in one
40 ml glass screw-top spray bottle (the headroom stops the finished spritz
overflowing), measured in drops: 44 drops in total.

## How it meets the brief

- **True to the notes:** top, heart and base are grouped exactly as the
  public notes describe them, with the patchouli kept modest so it supports
  the floral heart instead of burying it.
- **Easy to follow:** six numbered steps with an explicit drop count for
  every ingredient, a one-line kit list, and hands-on mixing that fits in
  one afternoon (the rests are passive waiting).
- **Ordinary and safe:** perfumer's alcohol or 90-proof vodka as carrier,
  perfume-grade oils only, bergamot FCF (bergapten reduced), and a 24-hour
  patch test before use built into the final step.

## Run it

Requires only Python 3 (standard library only — no arguments, input, network
or environment). From the repository root:

```sh
python3 -P -s main.py
wc -c /output/entry.txt   # expect 789 characters including the final newline
```

`main.py` creates `/output` if needed and writes the complete recipe there
as UTF-8 text. Running it twice gives a byte-identical file.

## Files

- `main.py` — the entrypoint; writes the recipe to `/output/entry.txt`.
- `STRATEGY.md` — how the recipe is put together, criterion by criterion.
- `LICENSE` — MIT.

See `STRATEGY.md` for the full reasoning, including the safety notes.

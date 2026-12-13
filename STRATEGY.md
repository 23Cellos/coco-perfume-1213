# Strategy

## The idea in one line

`Weekend Citrus-Rose Spritz` is an original inspired-by home perfume built
around one distinctive working method — **two rests**: the patchouli base and
the rose heart are mixed into the carrier and rested for 12 hours first, and
the bright Sicilian orange and bergamot top notes are held back until that
first rest is over, then rested for 12 hours more. The first rest lets the
patchouli mellow against the florals and musk; holding the citrus back keeps
the opening bright. No extra ingredient is needed for the twist — it is
purely a matter of order and timing.

## What the program does

`main.py` writes that single recipe — nothing else — to `/output/entry.txt`,
ready for the gate (UTF-8 text of 1 to 800 characters) and the judge. The
recipe is an original inspired-by blend built from the fragrance's public
notes; it does not claim to be identical to the branded perfume or to
reproduce its commercial formula, and its title says so.

## How the recipe maps to the public notes

The steps are ordered base, heart, then top, because that order is both clear
to follow and useful in the glass:

- **Base first (step 2):** patchouli oil 5 drops, vetiver oil 2 drops, vanilla
  oleoresin 4 drops, and white musk oil 7 drops. Adding the heavier base
  materials first, and swirling them into the carrier before the florals,
  gives the blend its dry, warm foundation. Patchouli and vetiver are kept
  deliberately modest so they support rather than bury the floral heart.
- **Heart (step 3):** May rose oil 5 drops, jasmine oil 3 drops, and lychee
  fragrance oil 2 drops. Rose and jasmine supply the floral centre, while a
  small amount of lychee fragrance oil supplies the fruity lift that a home
  blender can buy ready-made.
- **Top last, after the first rest (steps 5–6):** Sicilian orange oil 9 drops
  and bergamot FCF oil 7 drops. Holding the citrus back until the base and
  heart have rested together keeps their bright opening from being flattened
  by the heavier materials, and capping and shaking right afterwards spreads
  them through the carrier.

All nine public notes are named in the recipe itself: Sicilian orange and
bergamot on top; May rose, jasmine and lychee in the heart; and patchouli,
vetiver, vanilla and white musk at the base.

## How it meets the brief

| Judge's criterion | How the entry meets it |
|---|---|
| 1. A DIY recipe for a homemade perfume in the spirit of the public notes | The whole text is one recipe for a spray perfume to mix at home; the title carries an explicit "inspired by … not identical" disclaimer. |
| 2. Clear ordered steps and quantities a beginner could follow in an afternoon | Six numbered steps (carrier → base → heart → rest → top → rest/patch-test/use), a one-line kit list up front, and an explicit drop count for every one of the nine ingredients. The hands-on mixing is one afternoon's work; the rests are passive waiting. |
| 3. Public notes used as described | Top, heart and base are grouped exactly as the brief describes them, and the amounts keep the citrus top bright, the rose–jasmine–lychee heart central, and the patchouli–vetiver–vanilla–musk base supportive rather than dominant. |
| 4. Ordinary ingredients and household equipment, no lab gear, no long maceration | One clean 40 ml glass screw-top spray bottle (no cup, strainer or laboratory glassware), 30 ml perfumer's alcohol with plain 90-proof vodka as the household alternative, and a 24-hour total rest — not a weeks-long maceration. |
| 5. A distinct inspired-by blend with an idea of its own | The two-rest method: base and heart rest together for 12 hours before the citrus is added, mellowing the patchouli while keeping the opening bright — a working method of its own, achieved with no extra ingredient. |

## Ease, equipment and resting time

Everything is measured in drops and mixed directly in the spray bottle. The
screw-top matters because step 5 reopens the bottle to add the top notes. The
40 ml bottle is specified (rather than a 30 ml one) so that the 30 ml of
carrier plus 44 drops of oils leave headroom and do not overflow. The blend
rests in the dark for 12 hours, then 12 more hours in the dark after the top
notes are added — 24 hours in total, shaken twice during the first rest and
once during the second.
The separate 24-hour patch test in step 6 comes after the second rest and
before any spraying on the wrists or neck.

## Safety

Safety is built into the recipe rather than added as an afterthought:

- Only perfume-grade oils and fragrance oils are called for, and bergamot FCF
  (furocoumarin-free) is specified because the phototoxic furocoumarin
  bergapten is reduced in it, unlike ordinary bergamot oil.
- Step 6 requires a patch test — 1 drop of the finished blend behind the ear,
  left for 24 hours, with an instruction not to use the blend if the skin
  becomes red or itchy — before normal use.
- The blend is sprayed 1–2 sprays on the wrists or neck, and kept away from
  eyes, broken skin, children and flames (the carrier is alcohol).

The amounts should not be increased on a first attempt: drop sizes vary
between bottles, so the written counts are a starting point, not a licence to
double the blend.

## Running and verifying

No arguments, input, network or environment are needed — only a standard
Python 3 installation. From the repository root:

```sh
python3 -P -s main.py
wc -c /output/entry.txt   # expect 789
```

The program creates `/output` if necessary, guards the entry length (and
non-whitespace content) itself, and writes UTF-8 text with a single trailing
newline. Running it twice produces a byte-identical file.

## Fitting the gate

The text is 788 characters plus a final newline (789 characters in the file),
inside the 800-character gate. Characters were spent in priority order: the
title and disclaimer, the kit, the six numbered steps with an explicit drop
count for every ingredient, both rest periods, then the patch-test and
application warnings. Anything that did not help a beginner actually mix the
blend was left out.

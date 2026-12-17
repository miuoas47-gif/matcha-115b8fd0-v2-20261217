#!/usr/bin/env python3
"""The Perfect Iced Matcha Latte in Grams.

Writes recipe.md to $MAKEFUN_OUTPUT_DIR (default /output).
Standard library only, no arguments, deterministic.
"""

import os
import stat

RECIPE = """# The Perfect Iced Matcha Latte in Grams

One 350 ml glass, about 336 g as served. Every ingredient is weighed
on a 0.1 g scale; nothing is measured by spoon, splash, or guess.
The ratios are the recipe: **4.0 g matcha : 40 g whisking water :
170 g milk : 12 g honey : 110 g ice**, with 0.3 g salt. That is a
1:10 matcha-to-water whisk, strong enough that the roughly 35 g of
ice that melts in the first ten minutes lands the drink at full
flavour instead of washing it out — the usual failure of iced
matcha, and the reason this uses 4.0 g where a hot bowl of usucha
needs only 2 g.

## Ingredients

| Ingredient | Grams | Why this much |
|---|---:|---|
| Ceremonial-grade matcha | 4.0 g | Vivid colour and umami that survive milk and meltwater |
| Water at 75 C (167 F) | 40 g | 1:10 whisking ratio; hot enough to bloom, cool enough not to scorch |
| Whole milk (3.5% fat), at 4 C | 170 g | Fat carries matcha's flavour; cold milk slows ice melt |
| Honey | 12 g | Balances bitterness without flattening the green notes |
| Fine sea salt | 0.3 g | Suppresses bitterness and lifts sweetness; you should not taste salt |
| Large ice cubes (about 30 g each, so 3-4 cubes) | 110 g | Large cubes melt slowly and predictably; crushed ice dilutes fast |

Use matcha that is bright green and smells sweet and grassy, never
yellow-olive or hay-like; stale powder makes a dull, bitter latte no
technique can rescue. Keep it sealed, refrigerated, and use it
within a month of opening, letting the tin reach room temperature
before opening so condensation does not clump the powder.

## Method (about 3 minutes)

1. **Chill and stage (30 s).** Put the 110 g ice in a 350 ml glass,
   pour the 170 g cold milk over it, and set it aside. Building the
   cold base first means the whisked matcha is poured the second it
   is ready, while its foam and aroma are at their peak.
2. **Sift (20 s).** Sift the 4.0 g matcha through a fine mesh
   strainer into a wide bowl. Matcha is electrostatically clingy and
   forms dry pockets that whisking only coats, never breaks; those
   pockets are the bitter green lumps in a bad latte. Sifting is
   the single highest-value step in this recipe.
3. **Bloom (10 s).** Pour the 40 g water at 75 C (167 F) over the
   powder. Above 80 C, matcha's catechins turn harsh and the colour
   dulls toward olive; below 65 C it stays raw and chalky. If you
   have no thermometer, boil the water, then let it stand 2 minutes.
4. **Whisk (20-30 s).** With a bamboo chasen (or a small balloon
   whisk), whisk in a fast M/W motion from the wrist, tines barely
   touching the bowl, until the surface is an even layer of fine
   foam with no visible powder and no large bubbles. Stop as soon
   as it looks like wet paint with a foam cap; over-whisking beats
   in air that separates in the glass.
5. **Sweeten warm (15 s).** Stir the 12 g honey and 0.3 g salt into
   the warm matcha until completely dissolved. Sweetener stirred
   into cold milk sinks and streaks; dissolved in the warm whisk,
   every sip is seasoned evenly.
6. **Layer (15 s).** Pour the matcha slowly over the back of a
   spoon held just above the ice, or onto one large cube, so it
   floats as a green layer over the white milk instead of plunging
   through it. The gradient is not only beautiful: the first sips
   are matcha-forward, and the drink integrates as you go.
7. **Serve at once.** Drink within 10 minutes. Stir once, gently,
   after admiring the layers — or do not stir and let the glass
   grade itself from green to pale as the ice melts.

## Scaling

Multiply every ingredient by the same factor; keep the 75 C water
and the 1:10 whisking ratio unchanged.

| | Half (175 ml) | One glass (350 ml) | Two glasses (700 ml) |
|---|---:|---:|---:|
| Matcha | 2.0 g | 4.0 g | 8.0 g |
| Water at 75 C | 20 g | 40 g | 80 g |
| Whole milk | 85 g | 170 g | 340 g |
| Honey | 6 g | 12 g | 24 g |
| Fine sea salt | 0.15 g | 0.3 g | 0.6 g |
| Ice | 55 g | 110 g | 220 g |

## Calibrating to taste

Change one variable at a time, in these steps, and re-taste:

- **Stronger / more bitter-green:** matcha 4.0 g to 5.0 g, water
  40 g to 50 g (keep 1:10), everything else unchanged.
- **Softer / milkier:** milk 170 g to 200 g, ice 110 g to 90 g, so
  the glass and the dilution stay constant.
- **Less sweet:** honey 12 g to 8 g. **More sweet:** 12 g to 16 g.
  Past 16 g the honey's own flavour starts to cover the matcha.
- **No honey:** 10 g granulated sugar dissolved in the warm whisk,
  or 12 g maple syrup for a warmer, rounder sweetness.
- **Oat milk:** use 170 g barista oat milk, cut honey to 6 g (oat
  milk is already sweet) and raise matcha to 4.5 g with 45 g water,
  because oat's cereal flavour mutes the green notes.
- **Skim or low-fat milk:** keep every gram the same but expect a
  thinner body and a sharper bitter edge; add 2 g extra honey.
- **Caffeine note:** 4.0 g matcha carries roughly 120 mg caffeine,
  about a double espresso; halve the recipe for an afternoon glass.

## Troubleshooting

| Symptom | Cause | Fix, in grams |
|---|---|---|
| Bitter, harsh | Water over 80 C, or stale matcha | Whisk at 75 C; check the powder is bright green |
| Chalky, raw | Water under 65 C, or under-whisked | 75 C water; whisk the full 20-30 s to fine foam |
| Green clumps | Un-sifted powder | Sift the 4.0 g; whisking cannot fix dry pockets |
| Watery by minute five | Small or crushed ice, warm milk | 110 g large cubes; milk straight from the fridge at 4 C |
| Dull olive colour | Old matcha, or matcha sat after whisking | Fresh powder; pour within 30 s of whisking |
| Sweet at the bottom only | Honey added to cold milk | Dissolve the 12 g honey in the warm whisk instead |
| Layers collapse instantly | Poured too fast, from too high | Pour over a spoon or one cube, close to the surface |
| Flat, one-note | No salt, or honey over 16 g | Add the 0.3 g salt; pull honey back to 12 g |

## The target

First sip: cool milk, then a wave of sweet, grassy umami with a
clean bitter edge that clears instead of lingering. Colour a vivid
jade over white, foam-flecked on top, no sediment and no clumps.
If it tastes like sweet green milk, raise the matcha; if it tastes
like a health tonic, raise the honey. At 4.0 : 40 : 170 : 12 : 110
it should taste like neither — just matcha, cold and clear.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "recipe.md")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(RECIPE)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()

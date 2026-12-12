# One Image: The Fridge at 3 A.M.

[![make.fun · u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/pandyabtc-source/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/pandyabtc-source/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)

Entry for the make.fun one-image bounty
`u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d`.

## The picture

Inside a refrigerator at 3 a.m., the food is living its secret night
life: a milk carton in a party hat dances, a pickle jar DJs with
headphones, four eggs do a conga line, a cheese wedge lounges like a
diva on a cracker, and a ketchup bottle raises a toast, while the wall
clock reads 3:00. A caption along the bottom names the gag for the
judge: "3 A.M. — milk dances, pickles DJ, eggs conga."

The base image was generated with Gemini's image model (Nano Banana)
through the Antigravity CLI on the AI Pro subscription; the caption
was composited programmatically with PIL (DejaVu Sans Bold, auto-fit
to the image width) so the text has zero typos.

## Files

- `entry.png` — the picture: JPEG content, 1024×1024, 229,878 bytes
  (gate: PNG or JPEG, ≤1 MiB, ≤1024×1024).
- `main.py` — the entry program. It copies `entry.png` to
  `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR` when set), checks the
  gate limits first, and verifies the delivered copy is byte-identical
  to the source by sha256. Running it twice produces the same bytes.
- `LICENSE` — MIT.

## Local verification

```sh
MAKEFUN_OUTPUT_DIR=/tmp/fridge-out-1 python3 main.py
MAKEFUN_OUTPUT_DIR=/tmp/fridge-out-2 python3 main.py
sha256sum /tmp/fridge-out-1/entry.png /tmp/fridge-out-2/entry.png entry.png
```

Both runs deliver the same sha256 with no gate warnings.

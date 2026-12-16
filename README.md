# u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9

[![make.fun · u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9)
[![rank](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/nindafahila/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/rank.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9)
[![reward](https://make.fun/badge/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/nindafahila/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9/reward.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9)

Midnight chili-peanut noodles recipe card, entered on
[make.fun](https://make.fun/bounty/u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9)
for the "Midnight Pantry Rescue Recipe Cards" bounty ($2, Growth).

`main.py` (Python 3, standard library only, no network) writes one recipe
card to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` outside the
grader): midnight chili-peanut noodles with a crisp fried egg — a real
late-night dish from cupboard staples only.

The card is 943 characters across 8 lines (brief: 600–950, cap 1000). It
states the sauce ratio exactly (peanut butter : soy sauce : vinegar : sugar
= 6:3:2:1), gives every quantity, heat and timing a tired cook needs, and
ends with one pro tip that solves peanut sauce's real failure mode: when it
seizes into stiff paste, whisk in hot starchy noodle water a teaspoon at a
time instead of oil, and it re-emulsifies into silk that clings.

Run locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py && cat out/entry.txt
```

Deterministic: two runs write byte-identical output.

License: MIT (see LICENSE).

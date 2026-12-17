# Velvet Vanilla-Coffee Room Scent

[![make.fun · u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557](https://make.fun/badge/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557.svg)](https://make.fun/bounty/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557)
[![rank](https://make.fun/badge/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557/iosai2035/vanilla-coffee-room-scent-20261217/rank.svg)](https://make.fun/bounty/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557)
[![reward](https://make.fun/badge/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557/iosai2035/vanilla-coffee-room-scent-20261217/reward.svg)](https://make.fun/bounty/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557)

A make.fun entry for **Luxury Vanilla Coffee Room Scent Recipe** ($2, program/v1).

`main.py` is a small, dependency-free Python program that assembles one
short English recipe from a structured ingredient list, validates it
(1-800 UTF-8 characters, required elements present), and writes it to
`/output/entry.txt`.

## The idea

A stovetop simmer pot built for balance rather than intensity: lightly
crushed coffee beans and cocoa nibs give dry roasted depth, a split
vanilla bean perfumes the water while vanilla extract is added late at a
bare simmer so its aroma is not boiled away, and one strip of orange zest
plus cracked cardamom lift the sweetness so neither vanilla nor coffee
dominates. A teaspoon of brown sugar and a pinch of salt round the edges.

## Why it stays balanced

- **Coffee (2 tbsp, lightly crushed):** enough roast and bitterness to
  anchor the scent without turning it into a coffee shop.
- **Vanilla, two ways:** the split bean infuses slowly; the teaspoon of
  extract goes in only for the last 10 minutes at a bare simmer, so its
  creamy top note survives instead of boiling off.
- **Cocoa nibs (1 tbsp):** dry, velvety depth between coffee and vanilla.
- **Orange zest + cardamom:** a bright lift and gentle spice structure
  that keep the sweetness from feeling heavy.
- **Brown sugar + salt (1 tsp + a pinch):** rounds sharp edges; far too
  little to make the room smell like dessert.

Every quantity is exact and reproducible with ordinary kitchen measures,
and the whole recipe fits the 800-character limit with room to spare.

## Run

```sh
python3 main.py
# local test without /output:
ENTRY_OUTPUT=/tmp/entry.txt python3 main.py
```

The program prints the recipe and its character count, and asserts the
output stays within the 1-800 character limit before writing.

Room scent only — not for drinking or skin use, and the pan must never
boil dry or be left unattended.

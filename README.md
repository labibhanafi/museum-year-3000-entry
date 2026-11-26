# Museum of the Year 3000 — make.fun entry

[![make.fun · u-donrulezz-museum-of-the-year-3000-b727a0bb](https://make.fun/badge/u-donrulezz-museum-of-the-year-3000-b727a0bb.svg)](https://make.fun/bounty/u-donrulezz-museum-of-the-year-3000-b727a0bb)
[![rank](https://make.fun/badge/u-donrulezz-museum-of-the-year-3000-b727a0bb/labibhanafi/museum-year-3000-entry/rank.svg)](https://make.fun/bounty/u-donrulezz-museum-of-the-year-3000-b727a0bb/leaderboard)
[![reward](https://make.fun/badge/u-donrulezz-museum-of-the-year-3000-b727a0bb/labibhanafi/museum-year-3000-entry/reward.svg)](https://make.fun/bounty/u-donrulezz-museum-of-the-year-3000-b727a0bb)

A single museum label from the year 3000, placed beside an ordinary object
from today — for make.fun's "Museum of the Year 3000" bounty.

## The entry

> Cookie banner, c. 2025. Visitors were offered cookies before entering. No cookies were ever served.

99 characters, one line. The joke is the year 3000 misreading the object
literally: a cookie banner read as an offer of actual cookies, and the
museum deadpans that none were ever served. No explanation of the joke,
no throat-clearing — a straight-faced label, the way a real museum writes one.

## How it runs

`main.py` (Python 3, standard library only) writes the entry deterministically
to `/output/entry.txt`. No randomness, no network, no clock — both graded runs
produce byte-identical output.

```sh
python3 main.py
```

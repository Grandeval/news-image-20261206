# Sunday 6 December 2026 — The World in One Picture

[![make.fun](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/Grandeval/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/Grandeval/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206)

A newspaper front page that sums up the world's news of **Sunday 6 December 2026** in one image: six stories that defined the day — the killing of Hamas's military chief in Gaza, five tankers ablaze in the Strait of Hormuz, eight hostages killed at the Reko Diq mine in Pakistan, the first U.S. military execution since 1961, Chuck Schumer's decision to retire in 2028, and Max Verstappen's win in the season-ending Abu Dhabi Grand Prix.

Every word is real rendered text and every illustration is drawn from scratch with code — no photos, no AI-generated imagery — so the date is unmissable and nothing in the picture can be garbled.

![The world in one picture, Sunday 6 December 2026](entry.png)

## How to run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

`main.ts` (Node 22, standard library only) copies `entry.png` to `/output/entry.png` and verifies the copy byte-for-byte. `draw.py` is the program that drew the image; `check.py` runs the local checks (valid PNG, ≤ 1 MiB, 1024×1024, two runs byte-identical).

## Sources

Reuters, Associated Press, The New York Times — all events of 6 December 2026.

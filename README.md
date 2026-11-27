# The World in One Day — Thursday 26 November 2026

[![Competition](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![Rank](https://make.fun/badge/news-image-20261126/embongtuyul/makefun-news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![Reward](https://make.fun/badge/news-image-20261126/embongtuyul/makefun-news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126)

One illustrated front page that fits a whole news day — Thursday 26 November 2026, UTC — into 35 stories.

## What is on the page

- **Three illustrated leads.** New York's 100th Macy's Thanksgiving Day Parade, pushed back to Saturday by a nor'easter; India, eighteen years on from the 26/11 Mumbai attacks and seventy-seven years into its Constitution; and Game 3 of the world chess title match in Geneva, Gukesh against Sindarov.
- **Ten illustrated medium cards** carrying the rest of the day's big stories.
- **Stories 14–35, numbered**, in a running list down the page.
- **A world map with numbered pins**, so every story can be found on the globe.
- **THE DAY IN UTC**, a thin strip timestamping the day's key moments.
- **BY THE NUMBERS**, a strip of the figures that defined the day.
- **A region bar** that adds up to exactly 35 — every story counted once, in one region.
- **A DATE CHECK box**, listing eight near-miss stories that were left out because they belong to another day: the Houthi claim on Ras Tanura, the tanker mines in the Strait of Hormuz, the US tariff plan and the Shenzhou-24 docking (all 25 November); Real Madrid's 5–1 win over PSV (24 November); and COP31 closing without a pact plus the Ukrainian drone strike off Libya (22 November).

## How it runs

The entry point is `main.py`, standard library only. It copies the shipped `entry.jpg` into the output directory as `entry.png` (the name the grader expects, JPEG bytes and all):

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## How it was checked

Every story on the page was traced back to the wire it came from and dated by the day it happened, or was first reported, in UTC — never by the date a page was last updated. Anything that could not be pinned to 26 November was cut, and the eight closest calls are named in the DATE CHECK box instead of being quietly dropped.

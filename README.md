[![Competition](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![Rank](https://make.fun/badge/news-image-20261126/embongtuyul/makefun-news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![Reward](https://make.fun/badge/news-image-20261126/embongtuyul/makefun-news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126)

# The World in One Day — Thursday 26 November 2026

One image summing up the world's news of Thursday 26 November 2026: **35 stories,
9 regions, 13 sources**. Every story happened, or was first reported, on that day
(UTC). Scenes are drawn illustrations, not photographs.

- [Bounty page](https://make.fun/bounty/news-image-20261126)

## The front page

- **3 illustrated leads** — Macy's 100th Thanksgiving parade postponed to Saturday
  (nor'easter, 60 mph gusts); India marks 18 years since the 26/11 Mumbai attacks
  and 77 years of its Constitution; Gukesh meets Sindarov in Game 3 of the world
  title match in Geneva.
- **10 illustrated medium cards** — EU budget and Ukraine aid summit; Kyiv mall
  strike (4 hurt); Asian stocks bounce back; Virgin strike at 4 Australian
  airports; Bangladesh garment wage +36%; Swiss told to shut its office; Paris
  student march; US markets shut for the holiday; ₹15,000 crore aid for Nepal;
  Solomon Islands security pact with Australia.
- **Stories 14–35, numbered** — from Dhaka and New Delhi to Lusaka, Bogotá and
  Jakarta, each with its source.
- **World map with numbered pins 1–13**, a **THE DAY IN UTC** strip, a **BY THE
  NUMBERS** strip (100 / 4 / +36% / 81.5m), and a region bar that sums to 35.
- **DATE CHECK** — eight near-misses left out on purpose, with their real dates:
  the Houthi Ras Tanura claim, the Hormuz tanker mines, the US tariff plan and
  the Shenzhou-24 docking (all 25 Nov), Real Madrid 5–1 PSV (24 Nov), COP31
  ending without a pact and the Ukraine drone strike off Libya (22 Nov).

## How it runs

`main.py` is standard library only: it copies the shipped `entry.jpg` to
`$MAKEFUN_OUTPUT_DIR/entry.png`. No network, no dependencies.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

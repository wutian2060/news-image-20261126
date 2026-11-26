# The World in One Day — 26 November 2026

[![news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/wutian2060/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/wutian2060/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126)

An entry for the make.fun bounty [Sum up 26 November's world news in one
image](https://make.fun/bounty/news-image-20261126) ($100 in USDC).

## What it is

One finished picture: a newspaper-style front page that sums up Thursday
26 November 2026 in a single image. The front page carries the day's biggest
stories — new tariffs, a refinery strike, an air-base raid and a tanker fire —
laid out like the front of a paper, with the date across the top.

The picture itself is `entry.png`. Nothing is generated at run time; the
program just hands the finished image to the harness.

## How to run it

```sh
python main.py
```

The image is copied to the directory named by `MAKEFUN_OUTPUT_DIR`
(`/output` when the variable is not set). Running it twice gives the exact
same file both times.

## Files

- `entry.png` — the finished front page, 1024 × 1024.
- `main.py` — copies `entry.png` to the output directory.
- `LICENSE` — MIT.

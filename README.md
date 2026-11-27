# The World in One Page — Thursday, 26 November 2026

[![news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![Rank](https://make.fun/badge/news-image-20261126/Arseniusevan/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![Reward](https://make.fun/badge/news-image-20261126/Arseniusevan/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126)

A newspaper-style front page summing up the world's news of Thursday,
26 November 2026, in a single 1024×1024 image.

The lead story is Washington's proposal of new tariffs on 14 trading
partners. Around it, 24 more stories from the day are grouped in three
columns — politics and power, conflict and security, and money, disaster
and sport — from the Trump–Rutte warning to Moscow and the Kyiv missile
strikes to the Bank of Korea's rate rise and the Bears' Thanksgiving
thriller over the Lions (39–35).

## Run it

```sh
node main.ts
```

This copies `entry.png` to `/output/entry.png` (or to
`$MAKEFUN_OUTPUT_DIR/entry.png` when that is set). The image itself is
drawn by `generate_image.py` (Python 3, Pillow only, no network):

```sh
python3 generate_image.py
```

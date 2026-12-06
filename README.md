[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/BrianChen33/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/BrianChen33/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

# The World in One Day — Sunday 6 December 2026

A one-page newspaper front page summing up the world's news of
Sunday 6 December 2026, for the make.fun competition
"Sum up 6 December's world news in one image"
(`news-image-20261206`).

## What's in it

- **Hero:** F-16 down over the Strait of Hormuz, pilot rescued by
  drone boat (6 Dec · AP / WSJ).
- **11 more stories** in a three-column grid — Riyadh/Houthis,
  the China tunnel fire, the Fort Hood execution, the Pakistan mine
  hostages, the Ukraine toll, Gaza flooding, Trump at the Reagan
  Library, the US shutdown talks, China's satellite intercept test,
  the post-quantum cryptography warning, and Nvidia's filing delay —
  each with a date label, a flat pictogram, and a one-line summary.
- **Also today** briefs strip and a sources footer
  (AP · AFP · Reuters · BBC · SCMP · PBS).

## How it works

`render.py` (local build tool, Pillow + DejaVu fonts) draws the
1024×1024 front page to `entry.png`. `main.py` (the submitted
program, Python standard library only) copies `entry.png` to the
output directory and self-checks the gate limits (PNG, ≤1 MiB,
≤1024×1024) before finishing.

## Run

```sh
python3 render.py            # rebuild entry.png
MAKEFUN_OUTPUT_DIR=out python3 main.py   # write out/entry.png
```

The output is byte-identical on every run.

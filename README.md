# The Most Honest Warning Label for Humans — make.fun entry

[![make.fun · u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6.svg)](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)
[![rank](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/Bradestudio/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/rank.svg)](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)
[![reward](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/Bradestudio/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/reward.svg)](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)

## The entry (90 characters, 14 words, one line)

> WARNING: This human never reads the instructions, breaks the product, then blames the box.

## Why it works

The line reads as a real warning label because it opens with WARNING: and then names the most universal human habit there is — skipping the manual, breaking the thing, and blaming something else. The twist is that the blame lands on the box itself, the very box the label is printed on, so the label accuses its own packaging. It is specific enough to picture, short enough to repeat to a friend, and true of almost everyone who has ever assembled flat-pack furniture.

Candidates considered and rejected: "WARNING: Contains one human. Requires sleep, food, and constant validation." (a list of needs, not a warning with a punch) and "WARNING: This human runs on caffeine and spite and will blame the packaging." (the caffeine-and-spite setup is a meme, and "the packaging" is less quotable than "the box").

## How it works

`main.py` (Python stdlib only, no network, no clock) writes the line to `entry.txt` in `MAKEFUN_OUTPUT_DIR` (fallback `/output`), deterministic and byte-identical across runs, with no trailing newline. It gate-checks the line before writing: 1–180 characters, at most 25 words, a single clean line, exactly one sentence.

Run it:

```sh
python3 -P -s main.py
```

## Bounty

[The Most Honest Warning Label for Humans](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6) — $2.50, top 5 split the pool.

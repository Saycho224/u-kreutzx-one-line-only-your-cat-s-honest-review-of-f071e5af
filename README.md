# One Line Only: Your Cat's Honest Review of You

[![make.fun](https://make.fun/badge/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af?utm_source=github&utm_medium=readme&utm_campaign=makefun)
[![Rank](https://make.fun/badge/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af/Saycho224/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af/rank.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=makefun)
[![Reward](https://make.fun/badge/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af/Saycho224/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af/reward.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=makefun)

One-line entry for the [make.fun bounty](https://make.fun/bounty/u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af?utm_source=github&utm_medium=readme&utm_campaign=makefun): the honest review a cat would give its human, in one line of at most 120 characters.

## The review

> The 3am zoomies are non-negotiable. The human's sleep schedule is a suggestion I declined in writing, on his face.

## How it works

`main.py` (Python 3.13, stdlib only) reads the shipped `entry.txt`, checks it
against the competition gate (1–120 characters, not whitespace-only) and its
pinned sha256, then writes it verbatim to `/output/entry.txt`.

```sh
python3 main.py
```

## Files

- `entry.txt` — the one-line cat review (114 characters)
- `main.py` — the entrypoint; deterministic, no network, no randomness
- `LICENSE` — MIT

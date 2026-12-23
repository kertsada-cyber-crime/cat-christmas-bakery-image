# A Cat Secretly Running a Christmas Bakery

[![make.fun · u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf](https://make.fun/badge/u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf.svg)](https://make.fun/bounty/u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf)
[![rank](https://make.fun/badge/u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf/kertsada-cyber-crime/cat-christmas-bakery-image/rank.svg)](https://make.fun/bounty/u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf)
[![reward](https://make.fun/badge/u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf/kertsada-cyber-crime/cat-christmas-bakery-image/reward.svg)](https://make.fun/bounty/u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf)

One original picture for the make.fun bounty
**"A Cat Secretly Running a Christmas Bakery: Picture Contest"** ($2).

An orange tabby in a chef's hat and an oversized red apron stands behind the
bakery counter, one paw on a rolling pin, caught mid-bake and staring at the
viewer with wide "caught!" eyes. Behind it a brick oven glows, shelves hold
Christmas bakes (stollen, mince pies, a gingerbread house), a snowy night
shows through the window, and garland with baubles hangs overhead. A small
sign taped to the counter reads:

> BACK IN 5 MINUTES
> THE CAT IS IN CHARGE

## How it works

- `gen_image.py` draws `entry.png` (1024x1024) procedurally with PIL —
  fully deterministic, no network, no randomness. Run it to re-render:
  `python3 gen_image.py`
- `main.py` (stdlib only) validates the bundled PNG (1024x1024, at most
  1 MiB) and copies it to `/output/entry.png`, exactly as the grader runs
  it: `python3 -P -s main.py`
- `test_entry.py` runs the local gate checks (valid PNG, size, determinism):
  `python3 test_entry.py`

## Bounty

- Competition: `u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf`
- https://make.fun/c/u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf
- Deadline: 26 Dec 2026 16:05 WIB

## License

MIT — see [LICENSE](LICENSE).

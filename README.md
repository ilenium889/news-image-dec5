[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/ilenium889/news-image-dec5/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/ilenium889/news-image-dec5/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

# THE WORLD TODAY — Saturday 5 December 2026

A newspaper front page that sums up Saturday 5 December 2026's world news
in one 1024×1024 image, drawn from scratch with Python (PIL shapes and text
only — no photos, no copied art, no network).

## The day's stories

- **Lead:** a blast at Russia's Sarov nuclear research centre kills five;
  officials say there is no radiation risk.
- **Kyiv:** Russian airstrikes kill 25 and damage the German embassy;
  Germany summons Russia's ambassador.
- **Papua riots kill 62** in Indonesia over self-rule.
- **Kim Jong Un returns from China;** Xi says the two countries will
  tighten ties.
- **Congo and Rwanda sign a "peace treaty"** in Washington — fighting
  resumes within hours.
- **India hikes rates:** the RBI lifts the repo rate 50bp to 6%.
- **Epstein files bill passes** the US Senate; it goes to Trump.
- **Cheetah has cubs:** a Botswana cheetah gives birth to four cubs at
  India's Kuno National Park.
- Also today: Joshua Wong appeals his 10-year sentence, Trump may close the
  Kennedy Center, South Korea is to gain nuclear submarines, Iran holds
  missile drills, and flu surges across the US.

## How it works

`draw_image.py` draws `entry.png` (1024×1024, well under the 1 MiB limit).
`main.py` (Python 3.13, standard library only) copies `entry.png` to
`$MAKEFUN_OUTPUT_DIR` (or `/output`), first self-checking the gate limits:
PNG magic bytes, size ≤ 1 MiB, dimensions ≤ 1024×1024, and every chunk's CRC.
It exits 1 without writing anything if a check fails. The copy is byte for
byte, so two runs write identical bytes.

Run it locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

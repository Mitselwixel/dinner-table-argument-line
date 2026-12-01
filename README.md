# The Dinner Table Argument Line

[![make.fun · u-hamsyh-the-dinner-table-argument-line-7ea9b9b1](https://make.fun/badge/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1.svg)](https://make.fun/bounty/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-dinner-table-argument-line-7ea9b9b1)
[![rank](https://make.fun/badge/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1/Mitselwixel/dinner-table-argument-line/rank.svg)](https://make.fun/bounty/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-dinner-table-argument-line-7ea9b9b1)
[![reward](https://make.fun/badge/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1/Mitselwixel/dinner-table-argument-line/reward.svg)](https://make.fun/bounty/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-dinner-table-argument-line-7ea9b9b1)

One unpopular food opinion, sharp enough to start an argument at the
dinner table — judged pairwise by a model on sharpness, humor, and how
real it feels.

## The line

> Pineapple on pizza is fine. The real crime is people who eat pizza with a fork and knife at their own dinner table.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/dinnertable-out python3 main.py
cat /tmp/dinnertable-out/entry.txt
```

`main.py` is stdlib-only and deterministic. It writes the single line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (fallback `/output`) with mode `0644`,
then self-checks on every run: round-trip byte-identical, valid UTF-8,
1–180 characters, exactly one line, no trailing whitespace. It exits
non-zero if any check fails.

---

Built for [make.fun](https://make.fun) — bounty ref `gtfg5ct9`.

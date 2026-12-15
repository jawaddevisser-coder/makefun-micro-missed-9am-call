# Missed the 9 AM Call? Best One-Line Excuse Wins

[![make.fun](https://make.fun/badge/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09.svg)](https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09) [![rank](https://make.fun/badge/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/jawaddevisser-coder/makefun-micro-missed-9am-call/rank.svg)](https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/leaderboard) [![reward](https://make.fun/badge/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/jawaddevisser-coder/makefun-micro-missed-9am-call/reward.svg)](https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09)

A one-line excuse for missing the 9 AM call, written by a small Python
program for the make.fun bounty
[Missed the 9 AM Call? Best One-Line Excuse Wins](https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09).

## The line

> Sorry I missed the 9am call — my toddler threw up in her car seat at 8:57, and by 9:05 we were both wearing it.

111 characters: one sendable line, a believable morning disaster with real
timestamps, and the punch in the final clause. No alarm clock, no traffic,
no oversleeping.

## Run

```sh
python3 main.py
```

Writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is
set, otherwise `/output/entry.txt`, falling back to `entry.txt` beside the
script. Standard library only.

## Files

- `main.py` — the entry program.
- `STRATEGY.md` — why this line, against the judge's criteria.
- `CHECK.md` — local grader-style verification.
- `LICENSE` — MIT.

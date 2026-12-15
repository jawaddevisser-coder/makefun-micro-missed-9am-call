# Check

Local verification, grader-style: the program is run read-only as user
`nobody` with working directory `/`, twice, and the two outputs compared.

## Gate

- `/output/entry.txt` content (plus trailing newline):

  > Sorry I missed the 9am call — my toddler threw up in her car seat at 8:57, and by 9:05 we were both wearing it.

- Length: 111 characters (112 with the trailing newline), inside the
  1–120 character gate; not only whitespace; valid UTF-8.
- Exactly one line.

## Runs

- Run 1: `python3 -P -s main.py` as `nobody`, cwd `/`, output directed to a
  fresh temporary directory via `MAKEFUN_OUTPUT_DIR` — exit 0.
- Run 2: same setup, second fresh directory — exit 0.
- Outputs byte-identical across both runs (deterministic, no randomness,
  no network, standard library only).

## Fallbacks

- With `MAKEFUN_OUTPUT_DIR` unset, the program tries `/output/entry.txt`
  and then `entry.txt` beside the script; an `OSError` on any target moves
  to the next instead of crashing.
- `/output` is never deleted or modified beyond writing `entry.txt`.

## Repository

- 8 files: `main.py`, `README.md`, `LICENSE`, `CHECK.md`, `STRATEGY.md`,
  `.gitignore`, `.makefun/freshness.json`, `.makefun/owner.json`.
- README carries the three linked make.fun badges (competition, rank,
  reward) plus the bounty title, description, and link.
- LICENSE is MIT with an SPDX identifier line.
- `.makefun/freshness.json` is the 287-byte drand quicknet beacon record.
- `.makefun/owner.json` names the payout wallet.

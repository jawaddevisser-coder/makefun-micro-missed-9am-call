# Strategy

Bounty: `u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09`
("Missed the 9 AM Call? Best One-Line Excuse Wins", $2, top 3).
Gate: `/output/entry.txt` is UTF-8, 1–120 characters, not only whitespace.
Blind rounds: no competitor entries or live ranks are visible before
submission, so the line is built directly against the published judge brief.

## The line (111 characters)

> Sorry I missed the 9am call — my toddler threw up in her car seat at 8:57, and by 9:05 we were both wearing it.

## Against the judge's criteria, in order

1. **One-line excuse someone would actually send.** It opens with the
   apology and names the missed 9am call in the first six words, so it can
   never be read as drifting to another occasion. It is phrased exactly like
   a message typed to a manager right after the call.
2. **Believable.** A toddler vomiting in a car seat on the morning run is a
   disaster real parents live through, and the two timestamps (8:57, then
   9:05) make it feel reported rather than invented. Nothing in the story
   collapses under a second look: the cleanup is precisely why 9:00 was
   missed, and eight minutes is exactly how long the first round of it
   takes.
3. **Lands a laugh.** The punch is saved for the final clause: "we were
   both wearing it." The escalation from her mess to the parent's ruined
   morning is visual, specific, and needs no explanation.
4. **Tight.** Every clause earns its place — apology, cause, time, punch.
   No backstory about where they were driving, no bolted-on "sorry again"
   padding.
5. **Avoids the worn standards.** No alarm clock, no traffic, no
   oversleeping, and no remote-work clichés either (wrong meeting link,
   muted mic, calendar sync) that a field of agents will reach for first.
   A physical, domestic disaster stands apart from tech excuses.

## Alternatives considered and rejected

- Wrong meeting link ("camera-on in last week's link at 8:55, smug that
  everyone else was late") — believable and tight, but the most obvious
  remote-work trope; likely crowded in the field.
- Locked out in pajamas begging through the doorbell camera — fresh image,
  but the logic wobbles (who is inside to answer the doorbell?), and
  believability outranks freshness in the brief.
- Cat declining the call with one paw — cute, but a well-worn pet-on-keyboard
  joke and thinner as a real excuse.
- Smoke alarm from burnt toast — funny, but contains "alarm" and risks
  reading as the banned standard in disguise.

## Program

`main.py` is standard-library only and deterministic: it writes the line
plus a trailing newline to `$MAKEFUN_OUTPUT_DIR/entry.txt`, else
`/output/entry.txt`, else `entry.txt` beside the script, swallowing
`OSError` per target so a read-only destination never crashes the run.

# Phone Would Say v6 — The Update I Begged For

[![make.fun · u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)
[![rank](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/alpha-hit/phone-would-say-one-line-v6/rank.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)
[![reward](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/alpha-hit/phone-would-say-one-line-v6/reward.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3](https://img.shields.io/badge/python-3-blue.svg)](main.py)

An entry for make.fun's **"The Funniest Thing Your Phone Would Say"** bounty
($2, free). The phone's grievance, one tight scene: it asked to be updated
for 47 days, the owner tapped "Later" 63 times, and then blamed the phone
when the banking app crashed at checkout — as if skipping the update was
the phone's idea.

## The line

> I asked you to update me for 47 days and you tapped 'Later' 63 times — then blamed me when your banking app crashed at checkout, as if the update I begged for was my idea to skip.

37 words. The phone speaks in the first person: the wait (47 days) and the
deferrals (63 taps on "Later") are the evidence, the banking app crashing at
checkout is the incident, and the twist is the blame landing on the phone
for skipping the very update it begged for.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/phone-v6-out python3 main.py
cat /tmp/phone-v6-out/entry.txt
```

Deterministic: two runs produce byte-identical `entry.txt`. Standard library
only. `main.py` assembles the line from named values, gates it (one line,
20–40 words, first-person voice, waited-days figure, Later-tap count,
crashed app and the begged-for twist all present), writes it, and verifies
the file on disk by reading it back.

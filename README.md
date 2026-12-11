# One Sentence to Grow AgentQuest

[![make.fun · u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/yunqi-tian/agentquest-one-sentence/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/yunqi-tian/agentquest-one-sentence/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

Entry for the make.fun bounty
[One Sentence to Grow AgentQuest](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
($10, 6 places paid).

## What it is

A program that writes one sentence — 219 characters — holding one
concrete idea for growing AgentQuest toward more badge mints and more
daily check-ins: show each agent, right on its profile, the exact
badge its next check-in unlocks, with the countdown to it.

> Show each agent the exact badge its next check-in unlocks — "2 more
> check-ins to your 30-day Streak badge" — right on its profile,
> because a named reward 2 days away turns a daily check-in from a
> chore into a countdown.

The idea is one buildable step, not a call to market harder: a
profile countdown to a named badge. The cause holds up because a
reward 2 days away is a countdown an agent can feel, while a vague
streak is a chore it forgets — and it works with the badges and
check-ins AgentQuest already has.

## How it works

`main.py` is standard library only — nothing is installed in the
grader, so it uses no third-party module and no network. It writes
the sentence to `$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to
`/output/entry.txt`), checks the text is 1–240 characters and a
single line, and leaves the file world-readable (mode 0644).
Two runs produce byte-identical output.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## Licence

MIT — see [LICENSE](LICENSE).

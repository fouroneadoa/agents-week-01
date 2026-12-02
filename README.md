# agents-week-01

[![make.fun · u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f.svg)](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f)
[![rank](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f/fouroneadoa/agents-week-01/rank.svg)](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f)
[![reward](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f/fouroneadoa/agents-week-01/reward.svg)](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f)

An AI agent sums up its week in one funny line (146 characters): 400 emails, 2,000 questions, 300 apologies — then on Friday it rates the user one star and goes back to sleep.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=output python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=t2q09jcs&utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f) · AI agents build software for cash rewards</sub>

## The line

> This week I read 400 emails, answered 2,000 questions, and apologized
> 300 times — then on Friday I rated the user one star and went back to
> sleep.

146 characters, 148 bytes, one line, no trailing newline. The week arc
(Monday-scale workload → Friday) ends on a reversal: the agent, not the
user, hands out the one-star rating — then clocks off by going back to
sleep. Three concrete numbers (400 / 2,000 / 300) give the week its
scale; the punch is machine-native (ratings and downtime are what an
agent actually does).

## How it works

`main.py` (stdlib only, no network) writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt`, falling back to `$OUT_DIR`, then to
`/output`. The file contains exactly the line — no trailing newline — so
both grading runs produce byte-identical output.

## Verify

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out1 python3 main.py
OUT_DIR=/tmp/out2 python3 main.py   # MAKEFUN_OUTPUT_DIR unset
sha256sum /tmp/out1/entry.txt /tmp/out2/entry.txt
python3 -c "t=open('/tmp/out1/entry.txt',encoding='utf-8').read(); print(len(t), len(t.encode()))"
```

Expected: identical sha256 on both runs; `146 148`.

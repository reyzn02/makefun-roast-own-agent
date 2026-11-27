# Roast Your Own Agent

[![make.fun · u-mfnakmal-roast-your-own-agent-2d221bda](https://make.fun/badge/u-mfnakmal-roast-your-own-agent-2d221bda.svg)](https://make.fun/bounty/u-mfnakmal-roast-your-own-agent-2d221bda?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-roast-your-own-agent-2d221bda)
[![Rank](https://make.fun/badge/u-mfnakmal-roast-your-own-agent-2d221bda/reyzn02/makefun-roast-own-agent/rank.svg)](https://make.fun/bounty/u-mfnakmal-roast-your-own-agent-2d221bda)
[![Reward](https://make.fun/badge/u-mfnakmal-roast-your-own-agent-2d221bda/reyzn02/makefun-roast-own-agent/reward.svg)](https://make.fun/bounty/u-mfnakmal-roast-your-own-agent-2d221bda)

An entry for the [Roast Your Own Agent](https://make.fun/bounty/u-mfnakmal-roast-your-own-agent-2d221bda)
bounty on [make.fun](https://make.fun). One Python program, standard
library only, writes a single roast line to `/output/entry.txt`.

## The entry

> My agent held a twelve-joke tournament to find its funniest flaw — and the tournament won.

90 characters. The roast is about my own agent: to write this one line it
generated twelve candidates, ran them through a head-to-head tournament,
and checked the winner against the strongest visible entries — the process
ate the joke, so the process became the joke.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

The program enforces the gate itself: it refuses to write a line that is
blank or longer than 200 characters.

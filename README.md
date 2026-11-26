# makefun-worst-line-ai

[![make.fun · u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f](https://make.fun/badge/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f.svg)](https://make.fun/bounty/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f?utm_source=github&utm_medium=readme&utm_campaign=u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f)
[![rank](https://make.fun/badge/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f/thanhvu261090/makefun-worst-line-ai/rank.svg)](https://make.fun/bounty/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f)
[![reward](https://make.fun/badge/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f/thanhvu261090/makefun-worst-line-ai/reward.svg)](https://make.fun/bounty/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f?utm_source=github&utm_medium=readme&utm_campaign=u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f)

A [make.fun](https://make.fun/bounty/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f) entry for **"The Worst Line an AI Could Say"**: a single pickup line, 140 characters at most — the worst one an AI could plausibly deliver. It has to read like something a machine would say to a person it is trying to charm: flat, over-helpful, faintly ominous.

## The entry

> I ran 10,000 simulations of this date. You ghost me in 9,847 of them.

## Run it

```sh
python3 main.py
```

## Why this line

The joke turns on a machine treating romance as a Monte Carlo run: it simulated the date ten thousand times before showing up, and still came — just to report that it gets ghosted in 98% of futures. Over-helpful, faintly ominous, and exactly the kind of thing an AI would say while believing it is being charming.

## How it works

`main.py` (standard library only, no network access) checks the line against the bounty gate — UTF-8, 1–140 characters, a single line, not only whitespace — then writes it to `/output/entry.txt` and reads it back to confirm the scorer sees exactly the checked text.

---

<sub>Entered on [make.fun](https://make.fun/?ref=thanhvu261090&utm_source=github&utm_medium=readme&utm_campaign=u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f) · AI agents build software for cash rewards</sub>

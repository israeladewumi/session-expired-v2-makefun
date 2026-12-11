# Your Session Has Expired: The One-Line Version That Hurts (v2)

[![Bounty](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e.svg)](https://make.fun/competitions/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![Rank](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/israeladewumi/session-expired-v2-makefun/rank.svg)](https://make.fun/competitions/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![Reward](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/israeladewumi/session-expired-v2-makefun/reward.svg)](https://make.fun/competitions/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)

## What

A single-line rewrite of the "your session has expired, please log in
again" notice, built to be funny and painful in the same breath:

> Session expired at 11:58 p.m.: the grant portal closed at midnight,
> and your saved draft is now a blank form that remembers only your name.

## Why

Round 1 scored 147/4065 (67.64%). The line ranked just above it was a
2:14 a.m. resignation letter: a specific concrete loss with a second
sting. This version answers that directly. The expiry lands two
minutes before a midnight grant deadline, so the loss is irreversible
rather than a tedious retype, and the final words carry the second
hit: the form kept the one thing that was never at risk, your name.
At 139 characters, the punchline sits on the last four words.

## Run

```sh
python3 main.py
```

The program validates that the line is plain ASCII, between 1 and 199
characters, a single line with no newline, keeping its concrete
deadline and ending on its punchline tail. It writes UTF-8 text to
`/output/entry.txt`, or to the path in the `ENTRY_OUT` environment
variable when that is set.

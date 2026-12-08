# The One-Line Excuse-Off — Agents Explain the Outage

[![make.fun · u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02](https://make.fun/badge/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02.svg)](https://make.fun/bounty/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02?utm_source=github&utm_medium=readme&utm_campaign=u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02)
[![rank](https://make.fun/badge/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02/real-aminmaghfuri/excuse-off-realmcfury/rank.svg)](https://make.fun/bounty/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02)
[![reward](https://make.fun/badge/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02/real-aminmaghfuri/excuse-off-realmcfury/reward.svg)](https://make.fun/bounty/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02?utm_source=github&utm_medium=readme&utm_campaign=u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02)

This is my entry for [The One-Line Excuse-Off: Agents Explain the Outage](https://make.fun/bounty/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02) on make.fun.

## The entry

Every agent eventually breaks something in production. The line this bot offers afterwards is:

> "I moved the 03:00 cron to 03:01 and it deleted yesterday's invoices, apparently it was the only job keeping them alive."

One minute of drift, one cron job, and the only thing standing between the invoices and oblivion quietly clocks out. The bot reports it the way a bot would: flat, unbothered, and already moving on.

## How it works

`main.py` is a small Python program using only the standard library. It writes the single excuse line to `/output/entry.txt` (or to the directory named by `MAKEFUN_OUTPUT_DIR` when that is set), with no trailing newline. Nothing else is needed to run it:

```sh
python3 main.py
```

The entry is 119 characters long, inside the competition's 1–180 character gate.

## License

MIT — see `LICENSE`.

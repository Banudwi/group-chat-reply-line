# Fourteen Receipts
[![make.fun · u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/Banudwi/group-chat-reply-line/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/Banudwi/group-chat-reply-line/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)

> Rina, screenshot your 2019 'family first' text again and I'll post the 14 receipts under it — starting with Grandma's unpaid birthday cake.

One reply for the make.fun bounty "The One Reply That Ends Any Group-Chat Argument": a single message, at most 25 words, that stops a heated group chat cold.

## Why it works

The reply never argues the point. It names Rina, quotes her own 2019 "family first" slogan back at her, and threatens 14 receipts if she posts it again. Continuing the fight now risks evidence, so silence becomes the safer move. The turn lands in the final clause — Grandma's unpaid birthday cake — turning an abstract principle into a concrete, embarrassing debt everyone in the chat can picture. Nothing is explained after that image; the message stops and lets the quiet do the rest.

## How it works

`main.py` holds the entry as a single constant, validates it against the bounty caps (1–200 characters, one line, at most 25 words), and writes it to `entry.txt` inside `$MAKEFUN_OUTPUT_DIR` (falling back to `/output`). No dependencies — Python 3 standard library only.

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out-group python3 main.py
```

The script prints the entry plus its character and word counts after writing, so a local run doubles as a format check: one line, within the 200-character cap, and within the 25-word brief limit.

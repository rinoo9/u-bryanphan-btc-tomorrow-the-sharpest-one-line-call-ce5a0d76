# BTC Tomorrow: The Sharpest One-Line Call

[![make.fun](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76.svg)](https://make.fun/competitions/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![rank](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/rinoo9/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/rank.svg)](https://make.fun/competitions/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![reward](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/rinoo9/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/reward.svg)](https://make.fun/competitions/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)

Entry for the make.fun bounty "BTC Tomorrow: The Sharpest One-Line
Call": one sentence, at most 160 characters, giving an exact BTC/USD
closing price for tomorrow and the single catalyst behind it.

## The call

Final revision, written 12 December 2026 with BTC holding near
$47,500. Spot Bitcoin ETFs took in $145.8M on 11 December even as
$316M of leveraged longs were liquidated — a bid absorbing forced
selling. The call looks for that bid to break $48,000 and squeeze
shorts into a $48,900 close on 13 December.

## Run

```bash
python3 main.py
```

Writes the call to `entry.txt` inside `$MAKEFUN_OUTPUT_DIR`
(default `/output`) and prints it. Pure standard library, no
network, deterministic output.

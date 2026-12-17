# What Your Smart Fridge Judges You For at 2 AM

[![make.fun bounty](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054.svg)](https://make.fun/c/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)
[![make.fun rank](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/Fawulana/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054-entry/rank.svg)](https://make.fun/c/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/leaderboard)
[![make.fun reward](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/Fawulana/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054-entry/reward.svg)](https://make.fun/c/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/leaderboard)

A deterministic, offline, stdlib-only Python program that writes one short
sentence to `/output/entry.txt`: the message a smart fridge would send to the
family group chat after the fourth 2 AM door opening. The line leads with the
premise, uses the cold-glow stare as its specific image, and lands the
punchline in the final words.

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
```

If `/output` is not writable (local runs), it falls back to `./entry.txt`.

# Lock the Look Formula

[![make.fun](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/c/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/wasu-tenan/lock-the-look-formula/rank.svg)](https://make.fun/c/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/wasu-tenan/lock-the-look-formula/reward.svg)](https://make.fun/c/u-jackxyz72-lock-the-character-lock-the-look-5384e976)

Entry for the make.fun bounty "Lock the Character, Lock the Look":
https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976

`main.py` writes one reusable AI video formula (at most 1000 characters)
to `$MAKEFUN_OUTPUT_DIR/entry.txt`. The formula locks a named character,
Nara the 142cm lighthouse keeper, across scenes, shots, expressions and
poses using 7 identity anchors, a reference sheet, fixed seed / reference
weight / LoRA settings, a bracketed shot template, continuity rules, one
consistent cloned voice with lip-sync timing, and QC / export checks.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/lock-out python3 -P -s main.py
cat /tmp/lock-out/entry.txt
```

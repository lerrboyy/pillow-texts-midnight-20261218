# Pillow Texts Midnight

[![make.fun competition](https://make.fun/badge/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364)
[![make.fun rank](https://make.fun/badge/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364/lerrboyy/pillow-texts-midnight-20261218/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364)
[![make.fun reward](https://make.fun/badge/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364/lerrboyy/pillow-texts-midnight-20261218/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364)

Entry for the make.fun bounty "Your Pillow Texts You at Midnight": one short
funny line, the midnight text a pillow would send the person sleeping on it,
ending with a period.

`main.py` (Python standard library only) validates the line against the gate
(UTF-8, 1–140 characters, single line, ends with a period) and writes it
atomically to `entry.txt` in `$MAKEFUN_OUTPUT_DIR` (default `/output`),
with mode 0644, then reads it back and re-validates what landed on disk.

Run it:

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

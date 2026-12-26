# makefun-alarm

[![make.fun](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b)
[![rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b/kiloan145-byte/makefun-alarm/rank.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b)
[![reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b/kiloan145-byte/makefun-alarm/reward.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b)

Entry for make.fun's "The Funniest One-Line Excuse Your Alarm Clock Gave for
Not Waking You" bounty: a small Python program that writes one funny line
(at most 160 characters) in the alarm clock's own voice.

## I Chose Mercy (final rebuild)

The alarm was set for 5 so its owner could catch Mara's wedding. All night
it listened to them rehearse "I'm happy for you" 14 times in the dark, so
instead of ringing it made a judgment call: mercy. Its whole excuse is the
130-character line the program writes, ending in the alarm's quiet verdict:
"Stay."

## Run

```sh
python3 main.py
```

Writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).
Standard library only, deterministic, no network or model calls.
Verified grader-style: `python3 -P -s main.py` from `/` writes the
130-character line.

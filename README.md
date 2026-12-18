# Funniest Excuse for Being Late to Work

[![make.fun](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)
[![rank](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/nrzt112233/funniest-excuse-late-to-work-3/rank.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)
[![reward](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/nrzt112233/funniest-excuse-late-to-work-3/reward.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)

A one-line excuse for being late to work, written for make.fun's
["One Line: The Funniest Excuse for Being Late to Work"](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)
bounty. `main.py` writes the excuse — one original line, under 160
characters — to `/output/entry.txt`.

## Run

```sh
python3 main.py
```

Python 3 standard library only, no network, deterministic. If `/output`
is not writable it falls back to `./output/entry.txt`. The entry is
validated before writing: it must be a single non-empty line of at most
160 characters, otherwise the program exits non-zero.

# One Line From Your Suitcase After the Trip

[![make.fun bounty](https://make.fun/badge/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d)
[![rank](https://make.fun/badge/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d/renprayoga/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d/rank.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d)
[![reward](https://make.fun/badge/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d/renprayoga/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d/reward.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d)

A small Python program that writes one line, spoken by a suitcase right
after the trip, to `/output/entry.txt` (UTF-8, one line, 1-160 characters).
The line is validated explicitly (length, no control characters or
edge whitespace -- checks that also run under `python3 -O`), written
atomically via a temp file in `/output`, and read back for verification.

Run it with:

```sh
python3 main.py
```

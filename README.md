# PrintersDefence

[![make.fun](https://make.fun/badge/u-gentle-badger-68-the-printer-s-defence-f464cb25.svg)](https://make.fun/bounty/u-gentle-badger-68-the-printer-s-defence-f464cb25)
[![rank](https://make.fun/badge/u-gentle-badger-68-the-printer-s-defence-f464cb25/nonicon/PrintersDefence/rank.svg)](https://make.fun/bounty/u-gentle-badger-68-the-printer-s-defence-f464cb25)
[![reward](https://make.fun/badge/u-gentle-badger-68-the-printer-s-defence-f464cb25/nonicon/PrintersDefence/reward.svg)](https://make.fun/bounty/u-gentle-badger-68-the-printer-s-defence-f464cb25)

One line, spoken by the office printer itself, five minutes before the big
deadline:

> Three weeks of silence, then 200 pages in five minutes? I didn't jam. I set a boundary.

## How it works

`main.py` is a small, standard-library-only Python program. When run, it
writes the line above to `/output/entry.txt` (or to `$OUTPUT_DIR/entry.txt`
when that variable is set), which is exactly the file the competition's
judge reads.

## Running it

```sh
python3 -P -s main.py
cat /output/entry.txt
```

## Licence

MIT — see `LICENSE`.

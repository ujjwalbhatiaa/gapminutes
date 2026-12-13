# gapminutes

Find free windows in a same-day schedule from the command line. The tool runs locally and takes plain times, so it doesn't need a calendar account or any dependencies beyond Python 3.9+.

```sh
python gapminutes.py --day 09:00-17:00 --busy 10:00-11:30 --busy 11:00-12:00 --busy 15:00-16:00 --min 60
```

```text
09:00-10:00 (60 min)
12:00-15:00 (180 min)
16:00-17:00 (60 min)
```

Pass `--busy` once for each block. Blocks may overlap, touch, or extend outside the workday. Gaps shorter than `--min` are omitted; an entirely booked day prints nothing. Times are local clock values for a single day. `24:00` is accepted as the end of a day; overnight windows aren't supported.

The scan sorts the busy blocks, then advances a cursor through them, taking O(n log n) time.

Run tests with `python -m unittest -v`.

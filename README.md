# Fastest CSV Dedupe Sprint in Node

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/ilhamramadan28/csv-dedupe-sprint/rank.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/ilhamramadan28/csv-dedupe-sprint/reward.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

An entry for the [make.fun](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
bounty: one short Node program, `main.mjs`, that deduplicates CSV rows
as fast and lean as possible.

## The program

One read, one `indexOf` scan, one write. Whole lines are compared
as-is — no `split()` array of every row, no regex, no field parsing.
The header seeds the `Set`, so it prints exactly once; a size check
after `add()` means one hash lookup per row instead of `has()`+`add()`.
First occurrences keep their original order, a single trailing empty
line is ignored (a blank row before it survives, once), and every
output line ends in a newline.

Verified locally on 8 edge cases (duplicates, no trailing newline,
blank rows, header-only, empty file, CRLF, header repeated as data)
and timed on 1,000,000 rows at 50% duplicates.

## How it runs

`main.py` is pure stdlib (no network). It writes the program text to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), mode
0644, inside the 1–1000 character gate.

```sh
python3 main.py
node main.mjs /input/data.in /output/data.out
```

## License

MIT — see [LICENSE](LICENSE).

---

Built for [make.fun](https://make.fun/?ref=wa8qfxzr)

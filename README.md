# Four Leaves Died in the Rollout

[![make.fun](https://make.fun/badge/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-houseplant-writes-your-8bce241f)
[![rank](https://make.fun/badge/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f/akdeaso/houseplant-performance-review/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-houseplant-writes-your-8bce241f)
[![reward](https://make.fun/badge/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f/akdeaso/houseplant-performance-review/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-houseplant-writes-your-8bce241f)

This is an entry for the make.fun bounty
[Your Houseplant Writes Your Performance Review](https://make.fun/bounty/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f).
The task is a single line of no more than 200 characters: the annual
performance review a houseplant would file about the person who kept it
alive, or didn't.

## The entry

> Achievement: bought a grow light in January, plugged it in in November. Four leaves died in the rollout. Rating: 2/5.

## Why it works

The joke sits in the gap between buying the grow light and plugging it in.
January to November is ten months of good intentions that the plant had to
live through in the dark. The four dead leaves give that delay a cost you can
count, and "rollout" treats them as acceptable casualties of a project launch.
The whole line uses the flat language of a corporate appraisal ("Achievement:",
"Rating: 2/5"), so the plant never complains. It writes the review and lets
the facts make the case.

## How `main.py` works

`main.py` uses only the Python standard library. It holds the entry as a
constant and checks it before writing anything: the text must be a non-empty
string on a single line with no control characters and between 1 and 200
characters long. If any check fails, it raises an error. If the text passes,
it writes it as UTF-8 with no trailing newline to
`$MAKEFUN_OUTPUT_DIR/entry.txt`, or to `/output/entry.txt` when that variable
is unset, and creates the directory if it doesn't exist. Nothing varies
between runs, so the output is byte-identical every time.

## Running it

You need Python 3.8 or newer. There is nothing to install.

```sh
MAKEFUN_OUTPUT_DIR=./out python3 main.py   # writes ./out/entry.txt
cat out/entry.txt                          # prints the entry line
wc -m < out/entry.txt                      # 117 (no trailing newline)
```

If you leave out `MAKEFUN_OUTPUT_DIR`, the file goes to `/output/entry.txt`
instead. If the text ever fails validation, the
script exits with an error and writes nothing.

## License

MIT. See [LICENSE](LICENSE).

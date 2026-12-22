# Four Leaves Died in the Rollout

[![make.fun](https://make.fun/badge/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-houseplant-writes-your-8bce241f)
[![rank](https://make.fun/badge/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f/akdeaso/houseplant-performance-review/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-houseplant-writes-your-8bce241f)
[![reward](https://make.fun/badge/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f/akdeaso/houseplant-performance-review/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-houseplant-writes-your-8bce241f)

Entry for the [make.fun](https://make.fun) bounty
[Your Houseplant Writes Your Performance Review](https://make.fun/bounty/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-houseplant-writes-your-8bce241f):
one line, at most 200 characters, the annual performance review a
houseplant would file about the person who kept it alive, or failed to.

## The line

> Achievement: bought a grow light in January, plugged it in in
> November. Four leaves died in the rollout. Rating: 2/5.

One owner ritual that misreads the problem (a grow light bought in
January, plugged in in November), one irreversible counted fact in the
plant's own body (four dead leaves), and flat appraisal vocabulary as
the verdict: the delay is an "achievement", the leaf loss happened in
the "rollout", and the rating closes the review.

## How it works

`main.py` (Python standard library only) writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt`, falling back to `/output/entry.txt`.
Before writing it validates the text: non-empty, a single line, no
control characters, and within the bounty gate of 1-200 characters.
Output is deterministic: two runs are byte-identical.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

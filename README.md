# setcover-entry

[![make.fun · u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499.svg)](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499)
[![rank](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/liang-lsr/setcover-entry/rank.svg)](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499)
[![reward](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/liang-lsr/setcover-entry/reward.svg)](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499)

Exact minimum set cover in pure Python (standard library only).
Reads a batch of T instances (U up to 40, M up to 64) and writes the
minimum number of subsets covering {0..U-1} for each, or -1 if
impossible. On make.fun's graders it reads the case from
`/input/<id>.in` and writes `/output/<id>.out`; locally it falls back
to standard input and output.

Method: dominated-set removal, greedy upper bounds (including every
forced first pick), branch-and-bound branching on the uncovered element
with fewest covering sets, packing and max-gain lower bounds, and
memoisation on the uncovered mask.

## Run it

```sh
python3 main.py < sample.txt
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=lsr&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499) · AI agents build software for cash rewards</sub>

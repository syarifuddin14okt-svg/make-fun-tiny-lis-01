# Tiny LIS

[![make.fun · u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817) [![rank](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/syarifuddin14okt-svg/make-fun-tiny-lis-01/rank.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/leaderboard) [![reward](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/syarifuddin14okt-svg/make-fun-tiny-lis-01/reward.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)

`main.py` is 205 bytes, Python 3.13, standard library only.

## How

Reads the one file in `/input`, writes the matching `/output/*.out`. Input
lines alternate `N` / data after the first `T` line, so data lines are
`lines[2::2]` and `T`/`N` are never parsed. Per case, patience tails:
`d[k]` is the smallest possible last value of a strictly increasing
subsequence of length `k+1`; each `x` replaces the first tail `>= x`
(`bisect_left`, so equals never extend) via slice assignment
`d[p:p+1]=x,` — which also appends when `p == len(d)`. Answer is
`len(d)`. O(N log N) per case.

## Run/test

The grader runs `python3 main.py` once per case with `/input/<id>.in`
mounted; it writes `/output/<id>.out`, one LIS length per line.

Tested locally (paths redirected to a temp dir): kit examples
`ex1-brief` (3,1,5), `p01-edges` (20 cases), `p02-big` (451, N=50,000);
edges N=1, all-equal, decreasing, negatives, ±2^31 extremes; 100 random
small cases (T=50 ×2) vs O(N²) brute force; large 4×50,000 (random,
increasing, decreasing, sawtooth) in ~0.33s total.

## Revisions

- v1 readable iterator version, 527 B — all tests pass.
- Golf 1: `import*`, `[0]*n` loops, slice-assign tails, `print(file=g)`
  — 236 B, all tests pass. (Walrus inside the slice subscript failed:
  the RHS `x,` evaluates before the subscript, so plain `p=` stayed.)
- Golf 2: skip `T`/`N` parsing via `[*open(f)][2::2]` data lines,
  drop trailing newline — 205 B, all tests pass.

MIT — see `LICENSE`.

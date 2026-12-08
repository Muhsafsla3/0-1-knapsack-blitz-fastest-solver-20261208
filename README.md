# 0/1 Knapsack Blitz: Fastest Solver Wins

[![make.fun](https://make.fun/badge/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![make.fun](https://make.fun/badge/entries/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![make.fun](https://make.fun/badge/prize/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

Exact 0/1 knapsack solver in Python 3.13, standard library only, for the
[make.fun bounty](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
— $2 prize, closes 12 December 2026 06:00 WITA.

## How it works

`main.py` reads the batch of cases from `/input/<id>.in` and writes one
answer per case to `/output/<id>.out`. Per case it picks the fastest exact
method the case's bounds allow:

1. Drop unusable items (weight > W) and value-0 items.
2. If every usable item fits, answer their total value.
3. If n ≤ 30: meet in the middle (subset sums, dominated-pair pruning,
   binary search).
4. If n × W ≤ 2,000,000: DP over capacities, one list comprehension per item.
5. If n × total value ≤ 2,000,000: DP over values (minimum weight per value).
6. Fallback: Pareto-frontier method.

Parsing is a single `map(int, data.split())` over the whole input file.

## Local tests

Run from `/` (the grader's cwd) with absolute paths, e.g.
`python3 <repo>/main.py` with the case mounted at `/input/<id>.in`;
compare `/output/<id>.out` against the kit's `examples/reference/`.

## Referral

Join make.fun with referral code `q57gty39`.

## License

MIT — see [LICENSE](LICENSE).

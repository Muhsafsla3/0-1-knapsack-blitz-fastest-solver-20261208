"""0/1 Knapsack Blitz — fastest exact solver.

Reads the single batch file from /input/<id>.in, writes one answer per
case to /output/<id>.out. Stdlib only, single file.

Per case the solver dispatches in this order:
  1. drop unusable items (weight > W) and zero-value items;
  2. all-fit shortcut (total weight <= W);
  3. meet in the middle for n <= 30;
  4. DP over capacities when n * W <= 2_000_000;
  5. DP over values when n * total_value <= 2_000_000;
  6. Pareto-frontier fallback (should not occur under the stated bounds).
"""

import os
import sys
from bisect import bisect_right

CAP_LIMIT = 2_000_000
MITM_LIMIT = 30
INF = 10 ** 30


def parse_input(data):
    """Parse all integers from the raw input bytes.

    Returns a list of cases, each (N, W, [(weight, value), ...]).
    """
    nums = list(map(int, data.split()))
    if not nums:
        return []
    it = iter(nums)
    t = next(it)
    cases = []
    for _ in range(t):
        n = next(it)
        w = next(it)
        items = [(next(it), next(it)) for _ in range(n)]
        cases.append((n, w, items))
    return cases


def meet_in_middle(items, cap):
    """Exact meet-in-the-middle for n <= 30.

    Enumerate subset sums per half (pruning partial sums over capacity),
    sort the right half by weight, keep only strictly increasing values
    (drop dominated pairs), then binary-search the best fitting right
    pair for each left pair.
    """
    half = len(items) // 2
    left = items[:half]
    right = items[half:]

    def enum_sums(part):
        sums = [(0, 0)]
        for wt, val in part:
            sums += [(w + wt, v + val) for w, v in sums if w + wt <= cap]
        return sums

    left_sums = enum_sums(left)
    right_sums = enum_sums(right)
    right_sums.sort()
    # Keep only non-dominated pairs: strictly increasing value.
    pruned = []
    best_v = -1
    for w, v in right_sums:
        if v > best_v:
            pruned.append((w, v))
            best_v = v
    right_w = [w for w, _ in pruned]
    right_v = [v for _, v in pruned]

    best = 0
    for w, v in left_sums:
        rem = cap - w
        idx = bisect_right(right_w, rem) - 1
        if idx >= 0:
            total = v + right_v[idx]
            if total > best:
                best = total
    return best


def dp_weight(items, cap):
    """DP over capacities: dp[w] = best value with capacity exactly w."""
    dp = [0] * (cap + 1)
    for wt, val in items:
        dp[wt:] = [a if a >= b + val else b + val
                   for a, b in zip(dp[wt:], dp[:cap + 1 - wt])]
    return dp[cap]


def dp_value(items, cap, total_v):
    """DP over values: dp[v] = minimum weight to reach total value v."""
    dp = [INF] * (total_v + 1)
    dp[0] = 0
    for wt, val in items:
        dp[val:] = [a if a <= b + wt else b + wt
                    for a, b in zip(dp[val:], dp[:total_v + 1 - val])]
    for v in range(total_v, -1, -1):
        if dp[v] <= cap:
            return v
    return 0


def frontier_fallback(items, cap):
    """Pareto-frontier method: keep (weight, value) pairs no other pair
    beats, built item by item with merging and dominated-pair pruning."""
    frontier = [(0, 0)]
    for wt, val in items:
        merged = frontier + [(w + wt, v + val) for w, v in frontier
                             if w + wt <= cap]
        merged.sort()
        pruned = []
        best_v = -1
        for w, v in merged:
            if v > best_v:
                pruned.append((w, v))
                best_v = v
        frontier = pruned
    return frontier[-1][1] if frontier else 0


def solve_case(n, cap, items):
    """Maximum total value for one case."""
    # 1. Keep usable items only; value-0 items never help.
    usable = [(wt, val) for wt, val in items if wt <= cap and val > 0]
    if not usable:
        return 0
    n = len(usable)
    # 2. Everything fits.
    total_w = sum(wt for wt, _ in usable)
    if total_w <= cap:
        return sum(val for _, val in usable)
    # 3. Meet in the middle.
    if n <= MITM_LIMIT:
        return meet_in_middle(usable, cap)
    # 4. DP over capacities.
    if n * cap <= CAP_LIMIT:
        return dp_weight(usable, cap)
    # 5. DP over values.
    total_v = sum(val for _, val in usable)
    if n * total_v <= CAP_LIMIT:
        return dp_value(usable, cap, total_v)
    # 6. Pareto-frontier fallback.
    return frontier_fallback(usable, cap)


def main():
    try:
        names = os.listdir("/input")
    except OSError:
        return 0
    if not names:
        return 0
    in_name = names[0]
    in_path = os.path.join("/input", in_name)
    try:
        with open(in_path, "rb") as fh:
            data = fh.read()
    except OSError:
        return 0
    if not data:
        return 0
    cases = parse_input(data)
    out_lines = [str(solve_case(n, w, items)) for n, w, items in cases]
    out_name = in_name[:-3] + ".out" if in_name.endswith(".in") else in_name + ".out"
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        pass
    with open(os.path.join("/output", out_name), "w") as fh:
        fh.write("\n".join(out_lines))
        if out_lines:
            fh.write("\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())

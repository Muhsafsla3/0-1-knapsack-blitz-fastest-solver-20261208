# SPDX-License-Identifier: MIT
"""0/1 Knapsack Blitz: exact solver, fastest method per case.

Reads the batch of cases from /input/<id>.in (the only file in /input)
and writes answers to /output/<id>.out. Stdlib only.
"""
import os
import sys
from bisect import bisect_right

INF = 10 ** 30


def solve_case(n, W, items):
    """items: list of (weight, value). Returns max total value."""
    # 1. Keep usable items (weight <= W); value-0 items never help.
    usable = [(w, v) for w, v in items if w <= W and v > 0]
    if not usable:
        return 0
    n = len(usable)
    total_w = 0
    total_v = 0
    for w, v in usable:
        total_w += w
        total_v += v
    # 2. Everything fits.
    if total_w <= W:
        return total_v
    # 3. Meet in the middle for n <= 30.
    if n <= 30:
        return _mitm(usable, W)
    # 4. DP over capacities.
    if n * W <= 2000000:
        dp = [0] * (W + 1)
        for w, v in usable:
            dp[w:] = [a if a >= b + v else b + v
                      for a, b in zip(dp[w:], dp[:W + 1 - w])]
        return dp[W]
    # 5. DP over values.
    if n * total_v <= 2000000:
        dp = [INF] * (total_v + 1)
        dp[0] = 0
        for w, v in usable:
            dp[v:] = [a if a <= b + w else b + w
                      for a, b in zip(dp[v:], dp[:total_v + 1 - v])]
        for val in range(total_v, -1, -1):
            if dp[val] <= W:
                return val
        return 0
    # 6. Fallback: Pareto frontier (should not happen per the bounds).
    frontier = [(0, 0)]
    for w, v in usable:
        merged = frontier + [(fw + w, fv + v) for fw, fv in frontier
                             if fw + w <= W]
        merged.sort()
        pruned = []
        best_v = -1
        for fw, fv in merged:
            if fv > best_v:
                pruned.append((fw, fv))
                best_v = fv
        frontier = pruned
    return frontier[-1][1]


def _mitm(items, W):
    half = len(items) // 2
    left = items[:half]
    right = items[half:]

    def subsets(part):
        sums = [(0, 0)]
        for w, v in part:
            sums += [(sw + w, sv + v) for sw, sv in sums if sw + w <= W]
        return sums

    left_sums = subsets(left)
    right_sums = subsets(right)
    right_sums.sort()
    # Keep only pairs with strictly increasing value (drop dominated).
    rw = []
    rv = []
    best_v = -1
    for w, v in right_sums:
        if v > best_v:
            rw.append(w)
            rv.append(v)
            best_v = v
    best = 0
    for w, v in left_sums:
        rem = W - w
        i = bisect_right(rw, rem) - 1
        if i >= 0:
            cand = v + rv[i]
            if cand > best:
                best = cand
    return best


def main():
    try:
        names = os.listdir("/input")
    except OSError:
        return 0
    if not names:
        return 0
    in_path = os.path.join("/input", names[0])
    try:
        with open(in_path, "rb") as f:
            data = f.read()
    except OSError:
        return 0
    if not data:
        return 0
    nums = list(map(int, data.split()))
    if not nums:
        return 0
    t = nums[0]
    idx = 1
    out = []
    for _ in range(t):
        if idx + 1 >= len(nums):
            break
        n = nums[idx]
        W = nums[idx + 1]
        idx += 2
        items = []
        for _ in range(n):
            items.append((nums[idx], nums[idx + 1]))
            idx += 2
        out.append(str(solve_case(n, W, items)))
    base = names[0]
    if base.endswith(".in"):
        base = base[:-3] + ".out"
    else:
        base = base + ".out"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(os.path.join("/output", base), "w") as f:
            f.write("\n".join(out))
            if out:
                f.write("\n")
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())

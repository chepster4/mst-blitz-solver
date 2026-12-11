"""Minimum Spanning Tree solver — make.fun bounty.

Reads one undirected weighted graph and writes the exact total weight of
its minimum spanning tree, or -1 when the graph is not connected.

Grading I/O (per RULES.txt): read the only file in /input/<id>.in and write
the answer to /output/<id>.out. When /input is absent (local runs), fall
back to stdin/stdout so the same file can be tested by hand.

Algorithm: Kruskal over packed-integer edges. Each edge becomes one int
key = (w << 32) | (u << 16) | v (n <= 50000 < 2**16, w < 2**62), so sorting
one int list orders edges by weight exactly, with no tuple overhead.
Union-find is a single negative-size array: par[x] < 0 means x is a root
holding -size; find uses iterative path halving. The loop stops as soon as
n-1 edges are accepted. All weights are Python ints, so totals past 2**63
stay exact. Loops are skipped naturally (both ends share a root) and
duplicate edges are fine.
"""

import os
import sys


def solve(nums):
    n = nums[0]
    m = nums[1]
    if n == 1:
        return 0
    if m < n - 1:
        return -1
    # Pack edges into single ints; sorting them is sorting by weight.
    keys = [(nums[i + 2] << 32) | (nums[i] << 16) | nums[i + 1]
            for i in range(2, len(nums), 3)]
    keys.sort()
    par = [-1] * n
    total = 0
    taken = 0
    need = n - 1
    for k in keys:
        u = (k >> 16) & 0xFFFF
        v = k & 0xFFFF
        # find(u) with path halving, inlined
        x = u
        while par[x] >= 0:
            if par[par[x]] >= 0:
                par[x] = par[par[x]]
            x = par[x]
        ru = x
        # find(v) with path halving, inlined
        y = v
        while par[y] >= 0:
            if par[par[y]] >= 0:
                par[y] = par[par[y]]
            y = par[y]
        rv = y
        if ru != rv:
            # union by size: par[root] holds -size; more negative = bigger
            if par[ru] > par[rv]:
                ru, rv = rv, ru
            par[ru] += par[rv]
            par[rv] = ru
            total += k >> 32
            taken += 1
            if taken == need:
                break
    return total if taken == need else -1


def main():
    # The harness mounts the case at /input and collects /output; on the
    # process driver those mounts arrive as env vars pointing at host dirs
    # (MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR), while in a container the
    # vars name the mounts themselves. Prefer the vars, fall back to the
    # literal mount paths, then to stdin/stdout for local runs.
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        names = os.listdir(in_dir)
    except OSError:
        names = []
    if names:
        name = names[0]
        with open(in_dir + "/" + name, "rb") as f:
            data = f.read()
        stem = name[:-3] if name.endswith(".in") else name
        try:
            os.makedirs(out_dir, exist_ok=True)
        except OSError:
            pass
        out_path = out_dir + "/" + stem + ".out"
    else:
        data = sys.stdin.buffer.read()
        out_path = None
    nums = list(map(int, data.split()))
    ans = solve(nums)
    text = str(ans) + "\n"
    if out_path is not None:
        with open(out_path, "w") as f:
            f.write(text)
    else:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()

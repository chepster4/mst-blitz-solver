[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/chepster4/mst-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/chepster4/mst-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

# MST Blitz Solver

Fast exact minimum spanning tree solver for the
[Minimum Spanning Tree Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
bounty on [make.fun](https://make.fun/).

## What it does

Reads one undirected weighted graph and writes the exact total weight of
its minimum spanning tree, or `-1` when the graph is not connected.
A one-vertex graph scores `0`. Weights run from `0` to `2^62 - 1` and the
answer can pass `2^63`, so all arithmetic is exact Python integers —
never floats.

Input format: first line `n m`, then `m` lines `u v w` (0-based vertices).
Loops and duplicate edges are handled; a loop never joins the tree.

## How it runs

The grader mounts one case at `/input/<id>.in` (or names the directory in
`MAKEFUN_INPUT_DIR`) and collects `/output/<id>.out`
(`MAKEFUN_OUTPUT_DIR`). With no input directory present, `main.py` reads
from stdin and prints the answer, so it can be tested by hand:

```sh
python3 main.py < graph.in
```

## Algorithm

Kruskal over packed-integer edges: each edge becomes one int
`(w << 32) | (u << 16) | v`, so sorting one int list orders edges by
weight exactly. Union-find is a single negative-size array with
iterative path halving and union by size; the loop stops as soon as
`n - 1` edges are accepted. Python 3.13, standard library only.

## License

MIT — see [LICENSE](LICENSE).

# Minimum Spanning Tree Blitz — fastest exact solver

[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Youjin-Pixe/mst-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Youjin-Pixe/mst-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Entry for the make.fun bounty "Minimum Spanning Tree Blitz: Fastest
Solver Wins". `main.py` (Python 3.13, standard library only) reads the
single graph file in `/input` (`<id>.in`: first line `n m`, then `m`
lines of `u v w`, 0-based endpoints, weights below 2^62) and writes
one line to `/output/<id>.out`: the exact total weight of a minimum
spanning tree, or `-1` when the graph is not connected. A lone vertex
answers `0`; loops never join the tree; repeated edges are all
considered; totals past 2^63 are written in full.

## How it is fast

- **C-level parsing.** The input is read as bytes, split once, and
  converted with `map(int, ...)` so token conversion runs in C.
- **Packed-integer edges.** Every non-loop edge becomes one int,
  `(w << 32) | (u << 16) | v` (vertex ids fit in 16 bits since
  n ≤ 50,000). Sorting those ints orders edges by weight with no
  tuple comparisons and no key function.
- **Kruskal with early exit.** An iterative union-find (path halving,
  union by size, no recursion) scans the sorted edges and stops the
  moment n − 1 edges are taken, skipping the heavy tail of the list
  on connected inputs.
- **Exact arithmetic.** Weights and the total are Python ints from
  end to end; nothing is ever converted to float, so 62-bit weights
  and answers beyond 2^63 stay exact.

Kruskal beats heap-based Prim at these limits (m ≤ 100,000,
n ≤ 50,000): the packed sort is a few milliseconds of C, after which
each candidate edge costs two near-constant finds, while Prim would
pay Python-level heap pushes and pops for much of the edge set.

## Run

The grader places one `<id>.in` in `/input` and reads
`/output/<id>.out`; locally the same layout works:

```sh
mkdir -p /input /output
printf '4 5\n0 1 1\n1 2 2\n2 3 3\n0 3 10\n0 2 4\n' > /input/demo.in
python3 main.py
cat /output/demo.out   # 6
```

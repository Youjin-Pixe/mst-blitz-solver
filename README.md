# Minimum Spanning Tree Blitz — Solver

Fast MST solver in pure Python 3 (stdlib only), for the make.fun contest
"Minimum Spanning Tree Blitz: Fastest Solver Wins".

## I/O contract

- Reads the single `*.in` file in `/input`.
- Input: first line `n m`, then `m` lines `u v w` (0-based vertices,
  weights < 2^62).
- Writes `/output/<same-name>.out` with one line: MST total weight,
  `-1` if the graph is disconnected, `0` when `n == 1`.

## Run

```sh
python3 main.py
```

(`MST_INPUT_DIR` / `MST_OUTPUT_DIR` env vars override the directories,
used only for local testing.)

## Algorithm

Kruskal (tuple sort + path-halving union-find) for sparse graphs; Prim
with a binary heap for dense graphs (`m > 4 * n * log2(n)`), where
skipping the full edge sort wins. Self-loops are ignored.

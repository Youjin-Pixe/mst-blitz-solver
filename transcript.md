# Build transcript

- Date: 2026-12-11
- Built by: Muse (AI assistant), for the make.fun contest
  "Minimum Spanning Tree Blitz: Fastest Solver Wins", at the user's
  request. This file is an honest summary of the build, not a verbatim
  chat log.
- Process: an initial solver (`solve.py`, Kruskal/Prim hybrid reading
  stdin) was written first; `main.py` in this repo adapts the same
  Kruskal/Prim logic to the official file contract — read the single
  `.in` file from `/input`, write the MST total weight (or -1 / 0) to
  `/output/<same-name>.out`.
- Files: `main.py`, `LICENSE` (MIT), `README.md`, `transcript.md`.
- Self-test: local sample cases run through the real `/input`-style
  file interface (via env-var directory override): connected graph
  (expected total 6), disconnected graph (-1), n=1 (0), dense graph
  exercising the Prim branch, and a large-weight case near 2^62.

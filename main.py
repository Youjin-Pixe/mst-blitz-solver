"""Minimum Spanning Tree Blitz - fast solver (Python 3, stdlib only).

Official I/O contract:
  Input : the single ``*.in`` file inside ``/input``.
          First line "n m", then m lines "u v w" (0-based vertices,
          weights < 2**62).
  Output: ``/output/<same-name>.out`` containing one line: the total
          weight of the minimum spanning tree, or -1 if the graph is
          disconnected. n == 1 outputs 0.

Algorithm: Kruskal (sort + path-halving union-find) for sparse graphs,
Prim with a binary heap for dense graphs (m > 4 * n * log2(n)), where
avoiding the full edge sort wins.
"""
import os
import sys
from heapq import heapify, heappop, heappush


def solve(n, edges):
    """Return MST total weight, or -1 if disconnected. edges: (w, u, v)."""
    if n <= 1:
        return 0
    if len(edges) > n * max(1, n.bit_length()) * 4:
        return _prim(n, edges)
    return _kruskal(n, edges)


def _kruskal(n, edges):
    edges.sort()
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]  # path halving
            x = parent[x]
        return x

    for w, u, v in edges:
        ru, rv = find(u), find(v)
        if ru == rv:
            continue
        if size[ru] < size[rv]:
            ru, rv = rv, ru
        parent[rv] = ru
        size[ru] += size[rv]
        total += w
        taken += 1
        if taken == n - 1:
            return total
    return -1


def _prim(n, edges):
    adj = [[] for _ in range(n)]
    for w, u, v in edges:
        adj[u].append((w, v))
        adj[v].append((w, u))
    seen = bytearray(n)
    seen[0] = 1
    heap = list(adj[0])
    heapify(heap)
    total = 0
    taken = 0
    while heap and taken < n - 1:
        w, v = heappop(heap)
        if seen[v]:
            continue
        seen[v] = 1
        total += w
        taken += 1
        for w2, to in adj[v]:
            if not seen[to]:
                heappush(heap, (w2, to))
    return total if taken == n - 1 else -1


def parse(data):
    nums = list(map(int, data.split()))
    if len(nums) < 2:
        return 0, []
    n, m = nums[0], nums[1]
    vals = nums[2:2 + 3 * m]
    edges = []
    append = edges.append
    for i in range(0, len(vals) - 2, 3):
        u, v, w = vals[i], vals[i + 1], vals[i + 2]
        if u != v and 0 <= u < n and 0 <= v < n:
            append((w, u, v))
    return n, edges


def main():
    in_dir = os.environ.get("MST_INPUT_DIR", "/input")
    out_dir = os.environ.get("MST_OUTPUT_DIR", "/output")
    names = sorted(f for f in os.listdir(in_dir) if f.endswith(".in"))
    if not names:
        sys.exit("no .in file in " + in_dir)
    name = names[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        n, edges = parse(fh.read())
    answer = solve(n, edges)
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out"
    with open(os.path.join(out_dir, out_name), "w") as fh:
        fh.write(str(answer) + "\n")


if __name__ == "__main__":
    main()

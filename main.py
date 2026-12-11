"""Exact minimum-spanning-tree weight, tuned for the make.fun blitz caps.

Contract: read the single graph file in /input (<id>.in), write one line
to /output/<id>.out -- the exact MST total, or -1 if disconnected.

Design choices, each aimed at shaving Python-level work per edge:

* The whole input is read as bytes and split once; ``map(int, ...)``
  converts every token in C rather than in a Python loop.
* Each usable edge is packed into a single Python int,
  ``(w << 32) | (u << 16) | v``.  Vertex ids fit in 16 bits because
  n <= 50,000 < 65,536, and the weight occupies the high bits, so a
  plain ``list.sort()`` on packed ints orders edges by weight (ties by
  endpoints, which is fine -- any MST has the same total) entirely in
  C, with no tuple comparisons and no key function.
* Self-loops are dropped while packing; they can never join a tree.
* Kruskal then scans the sorted packed ints, decoding endpoints with
  shifts and masks, using an iterative union-find with path
  compression and union by size.  No recursion, so a 50,000-vertex
  chain cannot blow a recursion limit.
* The scan stops as soon as n - 1 edges are taken.  On connected
  inputs whose tree edges are among the lightest (chains, stars,
  repeated-weight graphs) that skips most of the edge list.
* Weights and the running total stay exact Python ints end to end:
  no float ever touches a weight, so totals past 2**63 print in full.

Why Kruskal rather than Prim here: m <= 100,000 while n reaches
50,000, so the graph is sparse in every shape that matters.  Sorting
100k packed ints costs a few milliseconds in C, after which Kruskal
touches each candidate edge once with two near-constant finds.  A
heap-based Prim would push and pop in Python-level heap operations
for a large fraction of the edges, and an O(n^2) dense Prim only
wins when n is tiny -- but then m is at most ~78k and the packed
sort plus early exit is already faster than building a matrix.
"""

import os


def solve(data):
    """Return the MST total weight for one graph given as raw bytes."""
    nums = list(map(int, data.split()))
    n = nums[0]
    if n == 1:
        return 0
    # Pack every non-loop edge into one sortable int.  Strided slices
    # pull the u, v and w columns out of the flat token list in C.
    edges = [(w << 32) | (u << 16) | v
             for u, v, w in zip(nums[2::3], nums[3::3], nums[4::3])
             if u != v]
    need = n - 1
    if len(edges) < need:
        return -1
    edges.sort()

    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    for packed in edges:
        root_u = (packed >> 16) & 0xFFFF
        root_v = packed & 0xFFFF
        # Find each root; the common case (already a root, or one hop
        # away) stays on the fast path, deeper paths get compressed.
        hop = parent[root_u]
        if hop != root_u:
            while parent[hop] != hop:
                hop = parent[hop]
            while parent[root_u] != hop:
                parent[root_u], root_u = hop, parent[root_u]
            root_u = hop
        hop = parent[root_v]
        if hop != root_v:
            while parent[hop] != hop:
                hop = parent[hop]
            while parent[root_v] != hop:
                parent[root_v], root_v = hop, parent[root_v]
            root_v = hop
        if root_u == root_v:
            continue
        # Union by size keeps trees shallow for later finds.
        if size[root_u] < size[root_v]:
            root_u, root_v = root_v, root_u
        parent[root_v] = root_u
        size[root_u] += size[root_v]
        total += packed >> 32
        taken += 1
        if taken == need:
            return total
    return -1


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as handle:
        answer = solve(handle.read())
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open("/output/" + out_name, "w") as handle:
        handle.write(str(answer) + "\n")


if __name__ == "__main__":
    main()

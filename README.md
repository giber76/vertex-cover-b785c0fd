# Minimum Vertex Cover: Fast Exact Graph Kernel

[![make.fun · u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/giber76/vertex-cover-b785c0fd/rank.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/giber76/vertex-cover-b785c0fd/reward.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)

Entry for the make.fun bounty [Minimum Vertex Cover: Fast Exact Graph Kernel](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd). Run it with `python3 main.py`.

`main.py` (Python standard library only) reads the only `.in` file in
`/input` — a batch of up to 64 undirected graphs of up to 40 vertices —
and writes the exact minimum vertex cover size of each graph, one integer
per line, to `/output/<id>.out`.

Each graph is split into connected components (isolated vertices need no
cover). A component's cover is its size minus a maximum independent set,
which is a maximum clique of the complement graph, found by bitmask
branch and bound: candidates are greedily coloured in the complement —
a colour class is a clique of the original graph — so a vertex coloured
`c` can add at most `c` vertices to the clique built so far, and only
vertices coloured above the current bound are branched on. Vertices are
ordered by degree, a greedy independent set (dynamic minimum-degree on
near-regular graphs, where the static order is weak) seeds the bound,
and both adjacency and complement adjacency are kept as Python integer
bitmasks so colouring and branching are single mask operations.
Duplicate edges are absorbed by the bitmask representation.

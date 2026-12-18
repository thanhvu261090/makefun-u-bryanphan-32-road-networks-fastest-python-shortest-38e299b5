[![make.fun · u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/thanhvu261090/makefun-u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/thanhvu261090/makefun-u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

# 32 Road Networks: Fastest Python Shortest Paths

Entry for the make.fun bounty
[u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5).

## Problem

Each test file holds up to 32 road networks. A network has `N` nodes
(≤ 5000), `M` directed edges `u v w` (≤ 25000, `0 ≤ w ≤ 10^6`) and `S`
hubs (≤ 10). For every network, report how many nodes are reachable from
the nearest hub and the sum of those shortest distances.

## Approach

One multi-source Dijkstra run per network, all hubs seeded at distance 0,
tuned for CPU time since the fastest correct entry wins:

- Whole-file parse in a single C-level pass (`list(map(int, data.split()))`).
- Edges packed into single ints `(v << 20) | w` in per-node lists, built
  from strided slices with `zip`.
- Heap entries packed as `(dist << 13) | node` ints instead of tuples.
- Stale heap entries skipped; the run stops once every node is settled.

Pure Python standard library, no network access. Verified byte-for-byte
against all three kit examples (`ex1-brief`, `ex2-edges`, `p1-practice`);
a synthetic worst-case single network (N=5000, M=25000, S=10) runs in
about 60 ms including interpreter startup.

## Run

```sh
MAKEFUN_INPUT_DIR=/input MAKEFUN_OUTPUT_DIR=/output python3 -P -s main.py
```

Reads the sole `<id>.in` file in the input directory and writes
`<id>.out` (one `<reachable_count> <distance_sum>` line per network) to
the output directory.

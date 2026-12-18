"""32 Road Networks: fastest Python shortest paths (make.fun entry).

Reads the single ``<id>.in`` file from ``MAKEFUN_INPUT_DIR`` (default
``/input``) and writes ``<id>.out`` into ``MAKEFUN_OUTPUT_DIR`` (default
``/output``).  Standard library only, no network.

Input: ``T`` maps.  Each map is ``N M S``, then ``S`` hub indices, then
``M`` directed edges ``u v w`` (0-based nodes, ``0 <= w <= 10**6``).
Output per map: ``<reachable_count> <sum_of_shortest_distances>`` from the
nearest hub, i.e. one multi-source Dijkstra run seeded with every hub at
distance 0.

Speed notes (least CPU wins):
* The whole file is parsed in one C-level pass: ``list(map(int, split()))``.
* Edges are stored as single packed ints ``(v << 20) | w`` (``w < 2**20``)
  in per-node lists, built from strided slices + ``zip`` so the triple
  unpacking happens without manual index arithmetic.
* Heap entries are packed ints ``(dist << 13) | node`` (``N <= 5000 <
  8192``), which compare faster than ``(dist, node)`` tuples.
* Stale heap entries are skipped, and the run stops as soon as every
  node has been settled.
"""

import os
from heapq import heapify, heappop, heappush

INF = 1 << 62
WEIGHT_MASK = (1 << 20) - 1  # weights are <= 10**6 < 2**20
NODE_MASK = (1 << 13) - 1  # node ids are < 5000 < 2**13


def solve(data):
    """Return the output text for one input file's raw bytes."""
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    pos = 1
    lines = []
    for _ in range(nums[0]):
        n, m, s = nums[pos], nums[pos + 1], nums[pos + 2]
        pos += 3
        hubs = nums[pos:pos + s]
        pos += s

        # Build adjacency: adj[u] is a list of packed (v, w) ints.
        adj = [[] for _ in range(n)]
        end = pos + 3 * m
        for u, v, w in zip(nums[pos:end:3], nums[pos + 1:end:3],
                           nums[pos + 2:end:3]):
            adj[u].append((v << 20) | w)
        pos = end

        # Multi-source Dijkstra: every hub starts settled-pending at 0.
        # The dist check also deduplicates repeated hub indices, and
        # zero-weight edges are handled naturally by the heap ordering.
        dist = [INF] * n
        heap = []
        for h in hubs:
            if dist[h]:
                dist[h] = 0
                heap.append(h)  # packed entry: (0 << 13) | h
        heapify(heap)

        settled = 0
        total = 0
        while heap:
            entry = heappop(heap)
            d = entry >> 13
            u = entry & NODE_MASK
            if d != dist[u]:
                continue  # stale entry, a shorter path already won
            settled += 1
            total += d
            if settled == n:
                break
            for edge in adj[u]:
                v = edge >> 20
                nd = d + (edge & WEIGHT_MASK)
                if nd < dist[v]:
                    dist[v] = nd
                    heappush(heap, (nd << 13) | v)
        lines.append(f"{settled} {total}")
    return "\n".join(lines) + "\n"


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = sorted(
        name for name in os.listdir(input_dir)
        if os.path.isfile(os.path.join(input_dir, name))
    )
    in_names = [name for name in names if name.endswith(".in")] or names
    name = in_names[0]
    stem = name[:-3] if name.endswith(".in") else os.path.splitext(name)[0]
    with open(os.path.join(input_dir, name), "rb") as fh:
        data = fh.read()
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, stem + ".out"), "w",
              encoding="ascii", newline="\n") as fh:
        fh.write(solve(data))


if __name__ == "__main__":
    main()

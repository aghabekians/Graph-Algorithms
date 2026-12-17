# Dijkstra's Shortest Path Algorithm

## Overview

This project implements Dijkstra's algorithm in Python
using a priority queue.

The objective is to calculate the shortest distances
from a single starting vertex to every other vertex
in a weighted graph.

The implementation uses the Lazy Dijkstra approach
with Python's `heapq` module.

## Theoretical Background

Dijkstra's algorithm solves the
**Single Source Shortest Path (SSSP)** problem.

It is based on the greedy algorithm design strategy.

At each iteration, the vertex with the smallest known
distance is selected for processing.

The algorithm is correct when all edge weights
are non-negative.

## Graph Representation

The weighted graph is represented using an adjacency list.

Each neighboring vertex is stored together with
the corresponding edge weight.

    graph = {
        'A': [('B', 4), ('C', 1)],
        'B': [('D', 1)],
        'C': [('B', 2), ('D', 5)],
        'D': []
    }

## Edge Relaxation

Relaxation is the process of improving the current
distance to a vertex.

The relaxation formula is:

$$
d(v) = \min(d(v), d(u) + w(u,v))
$$

Where:

- **u** - current vertex.
- **v** - neighboring vertex.
- **w(u,v)** - weight of the connecting edge.
- **d(u)** - current shortest distance to u.
- **d(v)** - current shortest distance to v.

If the newly calculated distance is smaller,
the stored distance is updated.

## Algorithm Steps

1. Initialize all vertex distances to infinity.
2. Set the starting vertex distance to zero.
3. Insert the starting vertex into the priority queue.
4. Extract the vertex with the smallest distance.
5. Ignore outdated queue entries.
6. Examine all outgoing edges.
7. Relax edges that improve existing distances.
8. Insert updated distances into the priority queue.
9. Repeat until the queue becomes empty.

## Implementation Details

### `dijkstra(graph, start)`

The function receives a weighted graph and a starting
vertex and returns a dictionary of shortest distances.

### Priority Queue

The priority queue stores pairs in the following format:

    (distance, vertex)

Python's `heapq` module provides efficient minimum
element extraction.

### Lazy Dijkstra

When a better distance is discovered, a new entry
is inserted into the heap.

Old entries are not removed immediately.

Instead, outdated entries are ignored when extracted:

    if d != dist[node]:
        continue

This avoids the need for a decrease-key operation.

## Main Variables

| Variable | Description |
|---|---|
| `graph` | Weighted adjacency list |
| `start` | Starting vertex |
| `dist` | Best known distances |
| `queue` | Priority queue |
| `node` | Current vertex |
| `d` | Extracted distance |
| `next_node` | Neighboring vertex |
| `weight` | Edge weight |
| `new_dist` | Newly calculated distance |

## Worked Example

Starting vertex: **A**

| Processed Vertex | A | B | C | D |
|---|---:|---:|---:|---:|
| Initial | 0 | ∞ | ∞ | ∞ |
| A | 0 | 4 | 1 | ∞ |
| C | 0 | 3 | 1 | 6 |
| B | 0 | 3 | 1 | 4 |
| D | 0 | 3 | 1 | 4 |

The shortest path from A to D is:

    A → C → B → D

Total path cost:

$$
1 + 2 + 1 = 4
$$

**Output:**

    {'A': 0, 'B': 3, 'C': 1, 'D': 4}

## Complexity Analysis

For a simple graph using a binary heap:

| Complexity | Value |
|---|---|
| Time Complexity | O((V + E) log V) |
| Auxiliary Space | O(V + E) |

The lazy priority queue may contain multiple entries
for the same vertex.

Heap insertion and extraction allow efficient selection
of the smallest tentative distance.

## Advantages

- Efficient weighted shortest path calculation.
- Uses a greedy optimization strategy.
- Suitable for many real-world routing problems.
- More efficient than repeated edge relaxation
  on many non-negative weighted graphs.

## Limitations

- Requires non-negative edge weights.
- Does not detect negative cycles.
- The implementation does not validate edge weights.
- Returns distances rather than complete shortest paths.
- Unreachable vertices retain an infinite distance.

## Applications

- GPS navigation
- Network routing
- Transportation optimization
- Game pathfinding
- Logistics
- Communication networks
- Graph-based recommendation systems

## Technologies

- Python 3
- heapq
- Dictionaries
- Lists
- Tuples
- Greedy algorithms

## How to Run

    python Dijkstra.py

## Conclusion

Dijkstra's algorithm is one of the fundamental solutions
to weighted shortest path problems.

The use of a priority queue allows the algorithm
to efficiently select and process vertices according
to their current minimum distances.

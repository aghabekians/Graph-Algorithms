# Bellman-Ford Shortest Path Algorithm

## Overview

This project implements the Bellman-Ford algorithm
for solving the Single Source Shortest Path problem.

Unlike Dijkstra's algorithm, Bellman-Ford supports
graphs containing negative edge weights.

It also detects negative-weight cycles that are
reachable from the starting vertex.

## Theoretical Background

Bellman-Ford calculates shortest distances by repeatedly
relaxing all edges of a weighted graph.

If a graph contains V vertices and no reachable negative
cycle, a shortest simple path contains at most V - 1 edges.

Therefore, V - 1 complete relaxation passes are sufficient
to calculate all finite shortest distances.

An additional relaxation pass is used to detect
negative-weight cycles.

## Graph Representation

The graph is represented using a vertex list
and a weighted edge list.

    nodes = ['A', 'B', 'C', 'D']

    edges = [
        ('A', 'B', 4),
        ('A', 'C', 5),
        ('B', 'C', -2),
        ('C', 'D', 3)
    ]

Each edge contains three elements:

    (source, destination, weight)

## Edge Relaxation

The main relaxation formula is:

$$
d(v) = \min(d(v), d(u) + w(u,v))
$$

If traveling through vertex u produces a shorter
distance to vertex v, the distance is updated.

## Algorithm Steps

1. Initialize all vertex distances to infinity.
2. Set the starting vertex distance to zero.
3. Repeat the relaxation process V - 1 times.
4. During each iteration, examine every edge.
5. Update distances whenever a shorter path is found.
6. Perform one additional relaxation pass.
7. If a reachable distance can still be reduced,
   report a negative-weight cycle.
8. Otherwise, return the shortest distances.

## Negative-Weight Cycles

A negative-weight cycle is a cycle whose total
edge weight is negative.

For example:

    A → B = 2
    B → C = -5
    C → A = 1

The total cycle weight is:

$$
2 - 5 + 1 = -2
$$

Repeated traversal of this cycle continuously reduces
the total path cost.

Therefore, a finite shortest path does not exist for
vertices whose distances can be reduced through that cycle.

## Implementation Details

### `bellman_ford(nodes, edges, start)`

The function receives:

- A list of vertices.
- A list of weighted edges.
- A starting vertex.

It returns a dictionary containing shortest distances.

If a reachable negative-weight cycle is detected,
the function returns `None`.

## Main Variables

| Variable | Description |
|---|---|
| `nodes` | List of graph vertices |
| `edges` | List of weighted edges |
| `start` | Starting vertex |
| `dist` | Best known distances |
| `u` | Source vertex |
| `v` | Destination vertex |
| `weight` | Edge weight |
| `i` | Relaxation iteration |

## Worked Example

Starting vertex: **A**

| Relaxed Edge | A | B | C | D |
|---|---:|---:|---:|---:|
| Initial | 0 | ∞ | ∞ | ∞ |
| A → B | 0 | 4 | ∞ | ∞ |
| A → C | 0 | 4 | 5 | ∞ |
| B → C | 0 | 4 | 2 | ∞ |
| C → D | 0 | 4 | 2 | 5 |

The shortest path from A to D is:

    A → B → C → D

Total path cost:

$$
4 - 2 + 3 = 5
$$

The remaining relaxation passes do not improve
the distances.

No reachable negative cycle is detected.

**Output:**

    {'A': 0, 'B': 4, 'C': 2, 'D': 5}

## Complexity Analysis

| Complexity | Value |
|---|---|
| Time Complexity | O(V × E + V) |
| Auxiliary Space | O(V) |

The algorithm examines E edges during each of
the V - 1 relaxation passes.

The additional cycle detection pass examines E edges.

## Bellman-Ford vs Dijkstra

| Property | Bellman-Ford | Dijkstra |
|---|---|---|
| Negative edges | Supported | Not supported |
| Negative cycle detection | Yes | No |
| Main method | Repeated relaxation | Greedy selection |
| Time Complexity | O(V × E + V) | O((V + E) log V) |

## Advantages

- Supports negative edge weights.
- Detects reachable negative-weight cycles.
- Simple mathematical foundation.
- Does not require a priority queue.

## Limitations

- Slower than Dijkstra on many large graphs.
- Repeatedly examines every edge.
- The implementation returns None for a reachable
  negative cycle rather than identifying affected vertices.
- Negative cycles outside the reachable component
  are not detected.

## Applications

- Network routing protocols
- Currency exchange graph analysis
- Arbitrage detection using transformed exchange rates
- Weighted dependency analysis
- Transportation optimization
- Negative cycle detection

## Technologies

- Python 3
- Dictionaries
- Lists
- Tuples
- Edge relaxation

No external libraries are required.

## How to Run

    python Bellman_Ford.py

## Conclusion

Bellman-Ford provides a more general shortest path
solution than Dijkstra by supporting negative weights
and detecting reachable negative cycles.

Its repeated relaxation strategy demonstrates an
important approach to graph optimization.

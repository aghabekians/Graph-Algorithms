# Floyd-Warshall Algorithm

## Overview

This project implements the Floyd-Warshall algorithm
in Python using dynamic programming.

The objective is to calculate the shortest distances
between every pair of vertices in a weighted graph.

The algorithm supports negative edge weights and
allows negative-weight cycle detection.

## Theoretical Background

Floyd-Warshall solves the
**All Pairs Shortest Path (APSP)** problem.

Unlike Dijkstra and Bellman-Ford, which calculate shortest
distances from a single starting vertex, Floyd-Warshall
calculates distances between all vertex pairs.

The algorithm is based on dynamic programming.

It gradually considers every vertex as a possible
intermediate vertex in a shortest path.

## Distance Matrix

The graph is represented using a square matrix.

Each matrix element represents the direct distance
between two vertices.

The diagonal contains zero because the distance
from a vertex to itself is zero initially.

Infinity represents the absence of a direct edge.

    inf = float('inf')

    matrix = [
        [0,   4,   5,   inf],
        [inf, 0,   -2,  inf],
        [inf, inf, 0,   3],
        [inf, inf, inf, 0]
    ]

## Dynamic Programming Recurrence

The main formula of the algorithm is:

$$
d_{ij} = \min(d_{ij}, d_{ik} + d_{kj})
$$

Where:

- **i** - starting vertex.
- **j** - destination vertex.
- **k** - intermediate vertex.
- **d(i,j)** - current shortest distance.
- **d(i,k) + d(k,j)** - distance through vertex k.

If traveling through vertex k produces a shorter path,
the distance matrix is updated.

## Algorithm Steps

1. Create the initial distance matrix.
2. Copy the matrix to preserve the original data.
3. Select a vertex k as an intermediate vertex.
4. Iterate through every starting vertex i.
5. Iterate through every destination vertex j.
6. Calculate the candidate distance through k.
7. Update the matrix if the candidate is smaller.
8. Repeat for every possible intermediate vertex.
9. Return the final shortest distance matrix.
10. Check the diagonal for negative cycles.

## Loop Structure

The implementation uses three nested loops:

    for k in range(n):
        for i in range(n):
            for j in range(n):

The intermediate vertex k must be processed
in the outermost loop.

This ensures that each iteration builds upon
the shortest distances calculated in previous stages.

## Implementation Details

### `floyd_warshall(matrix)`

The function receives a square distance matrix
and returns the updated shortest distance matrix.

The original matrix is preserved by creating
a separate copy.

During each iteration, the algorithm compares
the existing distance with a possible shorter
route through an intermediate vertex.

## Main Variables

| Variable | Description |
|---|---|
| `matrix` | Initial distance matrix |
| `dist` | Working distance matrix |
| `n` | Number of vertices |
| `k` | Intermediate vertex |
| `i` | Starting vertex |
| `j` | Destination vertex |
| `new_dist` | Candidate distance |

## Worked Example

### Initial Distance Matrix

| From / To | A | B | C | D |
|---|---:|---:|---:|---:|
| A | 0 | 4 | 5 | ∞ |
| B | ∞ | 0 | -2 | ∞ |
| C | ∞ | ∞ | 0 | 3 |
| D | ∞ | ∞ | ∞ | 0 |

Initially, the direct distance from A to C is 5.

Using B as an intermediate vertex:

$$
d(A,C) = \min(5, 4 + (-2)) = 2
$$

Using C as an intermediate vertex:

$$
d(A,D) = \min(\infty, 2 + 3) = 5
$$

Similarly:

$$
d(B,D) = -2 + 3 = 1
$$

### Final Distance Matrix

| From / To | A | B | C | D |
|---|---:|---:|---:|---:|
| A | 0 | 4 | 2 | 5 |
| B | ∞ | 0 | -2 | 1 |
| C | ∞ | ∞ | 0 | 3 |
| D | ∞ | ∞ | ∞ | 0 |

**Output:**

    [0, 4, 2, 5]
    [inf, 0, -2, 1]
    [inf, inf, 0, 3]
    [inf, inf, inf, 0]

## Negative Cycle Detection

After the algorithm finishes, diagonal elements
can be examined to detect negative cycles.

If any diagonal element is negative:

$$
d_{ii} < 0
$$

A negative-weight cycle exists in the graph.

The example program performs this check and reports
the presence of a negative cycle.

## Why the Algorithm Works

At each iteration, the algorithm expands the set
of vertices that may be used as intermediate vertices.

A shortest path between i and j either passes through
the newly selected intermediate vertex or does not.

The recurrence compares both possibilities and
preserves the smaller distance.

## Complexity Analysis

| Complexity | Value |
|---|---|
| Time Complexity | O(V³) |
| Space Complexity | O(V²) |

The cubic time complexity results from the three
nested loops.

The quadratic space complexity results from storing
the distance matrix.

## Shortest Path Algorithm Comparison

| Algorithm | Problem Type | Negative Edges |
|---|---|---|
| BFS | Single-source, unweighted | No |
| Dijkstra | Single-source, weighted | No |
| Bellman-Ford | Single-source, weighted | Yes |
| Floyd-Warshall | All-pairs, weighted | Yes |

## Advantages

- Calculates shortest distances between all vertex pairs.
- Supports negative edge weights.
- Simple dynamic programming recurrence.
- Allows negative cycle detection.
- Does not require a priority queue.

## Limitations

- Cubic time complexity.
- Quadratic memory consumption.
- Less suitable for very large graphs.
- Returns distances rather than complete paths.
- Does not individually mark vertex pairs affected
  by negative cycles.

## Applications

- Transportation network analysis
- All-pairs distance calculation
- Network optimization
- Graph connectivity analysis
- Route planning
- Distance matrix generation
- Dense weighted graph problems

## Technologies

- Python 3
- Two-dimensional lists
- Nested loops
- Dynamic programming
- Matrix representation

No external libraries are required.

## How to Run

    python Floyd-Warshall.py

## Conclusion

Floyd-Warshall demonstrates how dynamic programming
can solve complex graph optimization problems
through a simple mathematical recurrence.

By considering every vertex as a possible intermediate
point, the algorithm calculates shortest distances
between all pairs of vertices.

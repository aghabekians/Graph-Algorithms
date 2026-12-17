# Breadth-First Search (BFS)

## Overview

This project implements the Breadth-First Search (BFS)
algorithm in Python.

The implementation performs graph traversal and calculates
the shortest distances from a starting vertex to all
reachable vertices in an unweighted graph.

## Theoretical Background

Breadth-First Search explores a graph level by level.

Unlike DFS, which explores one branch deeply, BFS first
visits all immediate neighbors of the starting vertex
before moving to the next level.

BFS uses a **FIFO (First In, First Out) queue**.

Vertices are processed in the same order in which they
were discovered.

This property guarantees that BFS finds shortest paths
in unweighted graphs or graphs with equal positive
edge weights.

## Graph Representation

The graph is represented using an adjacency list:

    graph = {
        'A': ['B', 'C'],
        'B': ['A', 'D', 'E'],
        'C': ['A', 'F'],
        'D': ['B'],
        'E': ['B', 'F'],
        'F': ['C', 'E']
    }

## Algorithm Steps

1. Initialize an empty queue.
2. Add the starting vertex to the queue.
3. Assign distance 0 to the starting vertex.
4. Remove the first vertex from the queue.
5. Examine its neighboring vertices.
6. For each unvisited neighbor, calculate its distance
   and add it to the queue.
7. Repeat until the queue becomes empty.
8. Return the traversal order and shortest distances.

## Distance Calculation

The distance of a newly discovered vertex is calculated
using the following formula:

$$
d(v) = d(u) + 1
$$

Where:

- **u** - current vertex.
- **v** - newly discovered neighboring vertex.
- **d(u)** - distance from the starting vertex to u.
- **d(v)** - distance from the starting vertex to v.

## Implementation Details

### `bfs(graph, start)`

The function receives a graph and a starting vertex.

It returns two results:

- The order in which vertices were visited.
- The shortest distance to each reachable vertex.

The implementation uses `collections.deque` for efficient
insertion and removal of queue elements.

The distance dictionary also serves as a visited structure.

## Main Variables

| Variable | Description |
|---|---|
| `graph` | Graph adjacency list |
| `start` | Starting vertex |
| `queue` | FIFO queue |
| `node` | Current vertex |
| `next_node` | Neighboring vertex |
| `dist` | Shortest distances |
| `order` | Traversal order |

## Worked Example

Starting vertex: **A**

| Level | Vertices | Distance |
|---:|---|---:|
| 0 | A | 0 |
| 1 | B, C | 1 |
| 2 | D, E, F | 2 |

The algorithm visits A first, followed by B and C,
and then D, E and F.

**Traversal output:**

    ['A', 'B', 'C', 'D', 'E', 'F']

**Shortest distances:**

    {'A': 0, 'B': 1, 'C': 1,
     'D': 2, 'E': 2, 'F': 2}

## Complexity Analysis

| Complexity | Value |
|---|---|
| Time Complexity | O(V + E) |
| Space Complexity | O(V) |

Each reachable vertex is added to the queue once,
and each outgoing edge is examined.

The queue and distance dictionary require additional memory.

## BFS vs DFS

| Property | BFS | DFS |
|---|---|---|
| Data Structure | Queue | Stack or recursion |
| Traversal | Level by level | Branch by branch |
| Unweighted shortest path | Guaranteed | Not guaranteed |
| Time Complexity | O(V + E) | O(V + E) |

## Advantages

- Guarantees shortest paths in unweighted graphs.
- Simple implementation.
- Visits vertices in increasing distance order.
- Avoids repeated vertex processing.

## Limitations

- Does not directly solve arbitrary weighted shortest
  path problems.
- May require significant memory for wide graphs.
- The current implementation returns distances rather
  than complete paths.

## Applications

- Unweighted shortest path problems
- Social network analysis
- Web crawling
- Network broadcasting
- Puzzle solving
- Level-order traversal
- Graph connectivity analysis

## Technologies

- Python 3
- collections.deque
- Dictionaries
- Lists

## How to Run

    python BFS.py

## Conclusion

Breadth-First Search is an efficient graph traversal
algorithm that explores vertices according to their
distance from a starting vertex.

Its shortest-path property makes it particularly useful
for unweighted graph problems.

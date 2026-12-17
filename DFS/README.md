# Depth-First Search (DFS)

## Overview

This project implements the Depth-First Search (DFS)
algorithm in Python for graph traversal.

DFS explores a graph by moving as deeply as possible
along each branch before backtracking and exploring
alternative branches.

The implementation uses recursion and an adjacency list
to represent the graph.

## Theoretical Background

A graph is a mathematical structure defined as:

G = (V, E)

Where:

- **V** - set of vertices.
- **E** - set of edges connecting the vertices.

DFS starts from a selected vertex and recursively visits
its unvisited neighbors.

When a vertex has no unvisited neighbors, the algorithm
returns to the previous vertex. This process is called
**backtracking**.

DFS can be implemented using:

- Recursion
- An explicit stack

This project uses the recursive approach.

## Graph Representation

The graph is represented using an adjacency list,
implemented as a Python dictionary.

    graph = {
        'A': ['B', 'C'],
        'B': ['A', 'D', 'E'],
        'C': ['A', 'F'],
        'D': ['B'],
        'E': ['B', 'F'],
        'F': ['C', 'E']
    }

Each key represents a vertex, while its associated list
contains the neighboring vertices.

## Algorithm Steps

1. Create an empty set for visited vertices.
2. Create an empty list for the traversal order.
3. Start from the selected vertex.
4. Mark the current vertex as visited.
5. Add it to the traversal order.
6. Recursively visit each unvisited neighbor.
7. Backtrack when no unvisited neighbors remain.
8. Return the final traversal order.

## Implementation Details

### `dfs(graph, start)`

The main function initializes the required data structures
and starts the recursive traversal.

### `go(node)`

The recursive function marks the current vertex as visited
and explores its unvisited neighbors.

The visited set prevents repeated visits and infinite
recursion when the graph contains cycles.

## Main Variables

| Variable | Description |
|---|---|
| `graph` | Graph adjacency list |
| `start` | Starting vertex |
| `node` | Current vertex |
| `next_node` | Neighboring vertex |
| `visited` | Set of visited vertices |
| `order` | Final traversal order |

## Worked Example

Starting vertex: **A**

| Step | Visited Vertex | Traversal Order |
|---:|---|---|
| 1 | A | A |
| 2 | B | A, B |
| 3 | D | A, B, D |
| 4 | E | A, B, D, E |
| 5 | F | A, B, D, E, F |
| 6 | C | A, B, D, E, F, C |

**Output:**

    ['A', 'B', 'D', 'E', 'F', 'C']

The traversal order depends on the order of neighbors
in the adjacency list.

## Complexity Analysis

Let V be the number of vertices and E the number of edges.

| Complexity | Value |
|---|---|
| Time Complexity | O(V + E) |
| Space Complexity | O(V) |

Each reachable vertex is visited once, and each outgoing
edge is examined during traversal.

The additional memory is used by the visited set,
recursion stack and traversal list.

## Advantages

- Simple recursive implementation.
- Efficient graph traversal.
- Useful for exploring graph structure.
- Can be extended for cycle detection.
- Does not require a FIFO queue.

## Limitations

- Does not guarantee the shortest path.
- Deep recursion may exceed Python's recursion limit.
- The current implementation explores only vertices
  reachable from the starting vertex.

## Applications

- Connected component detection
- Cycle detection
- Maze solving
- Topological sorting
- Graph connectivity analysis
- Dependency exploration
- Backtracking problems

## Technologies

- Python 3
- Dictionaries
- Lists
- Sets
- Recursion

No external libraries are required.

## How to Run

    python DFS.py

## Conclusion

Depth-First Search is a fundamental graph traversal
algorithm that explores vertices through recursive
branch expansion and backtracking.

It also provides the foundation for more advanced
graph algorithms, including topological sorting
and cycle detection.

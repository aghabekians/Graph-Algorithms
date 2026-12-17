# Topological Sorting Using DFS

## Overview

This project implements topological sorting for
directed acyclic graphs using Depth-First Search.

The objective is to arrange vertices in a linear order
that satisfies all directed dependencies.

The implementation also detects directed cycles.

## Theoretical Background

Topological sorting is defined for a
**Directed Acyclic Graph (DAG)**.

A DAG is a directed graph that does not contain
any directed cycles.

For every directed edge:

$$
u \rightarrow v
$$

Vertex u must appear before vertex v in the final order.

A graph may have multiple valid topological orders.

If the graph contains a directed cycle, no valid
topological ordering exists.

## Graph Representation

    graph = {
        'A': ['B', 'C'],
        'B': ['D'],
        'C': ['D', 'E'],
        'D': ['F'],
        'E': ['F'],
        'F': []
    }

Each directed edge represents a dependency between
two vertices.

## DFS State Representation

The implementation assigns one of three states
to every vertex:

| State | Description |
|---:|---|
| 0 | Unvisited vertex |
| 1 | Vertex currently being processed |
| 2 | Completely processed vertex |

These states allow the algorithm to detect cycles
during recursive traversal.

## Algorithm Steps

1. Initialize every vertex with state 0.
2. Create an empty ordering list.
3. Start DFS from each unvisited vertex.
4. Change the current vertex state to 1.
5. Recursively process its unvisited neighbors.
6. If an active neighbor is encountered, detect a cycle.
7. After processing all neighbors, change the state to 2.
8. Append the current vertex to the ordering list.
9. Reverse the resulting list.

## Why Reverse the Order?

DFS adds a vertex to the ordering list only after
processing all of its outgoing dependencies.

As a result, vertices appear in reverse topological order.

Reversing the list ensures that each predecessor
appears before its successors.

## Implementation Details

### `top_sort(graph)`

Initializes vertex states, performs DFS traversal
and returns the reversed finishing order.

### `go(node)`

Recursively processes neighboring vertices and detects
directed cycles.

If the algorithm encounters a vertex with state 1,
it raises:

    ValueError("Graph has a cycle")

## Main Variables

| Variable | Description |
|---|---|
| `graph` | Directed adjacency list |
| `state` | Processing state of each vertex |
| `node` | Current vertex |
| `next_node` | Outgoing neighboring vertex |
| `order` | DFS finishing order |

## Worked Example

Given dependencies:

    A → B
    A → C
    B → D
    C → D
    C → E
    D → F
    E → F

DFS finishing order:

    F → D → B → E → C → A

After reversing:

    A → C → E → B → D → F

**Output:**

    ['A', 'C', 'E', 'B', 'D', 'F']

This ordering satisfies every directed dependency.

## Complexity Analysis

| Complexity | Value |
|---|---|
| Time Complexity | O(V + E) |
| Space Complexity | O(V) |

Every vertex and edge is processed during DFS.

The additional space is required for vertex states,
the ordering list and the recursion stack.

## Topological Sorting Methods

Two common approaches are:

| Method | Main Data Structure |
|---|---|
| DFS-based sorting | Recursion or stack |
| Kahn's algorithm | Queue and in-degree |

This project implements the DFS-based approach.

## Advantages

- Efficient dependency ordering.
- Detects directed cycles.
- Supports disconnected DAGs.
- Linear time complexity.

## Limitations

- Works only on directed acyclic graphs.
- The ordering is not necessarily unique.
- Recursive implementations may exceed Python's
  recursion limit on deep graphs.

## Applications

- Task scheduling
- Project management
- Course prerequisite ordering
- Software dependency resolution
- Build systems
- Workflow execution
- Shortest paths in DAGs

## Technologies

- Python 3
- Dictionaries
- Lists
- Recursion

## How to Run

    python Topological_Sort.py

## Conclusion

Topological sorting provides an efficient method
for organizing tasks and dependencies.

By using DFS finishing times and vertex states,
the implementation produces a valid ordering while
detecting invalid cyclic dependencies.

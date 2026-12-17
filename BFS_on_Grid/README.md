# Breadth-First Search on a Grid

## Overview

This project implements Breadth-First Search (BFS)
for finding the shortest path length in a two-dimensional
grid containing obstacles.

The objective is to determine the minimum number of
moves required to reach an exit from a starting cell.

## Theoretical Background

A two-dimensional grid can be represented as an
**implicit unweighted graph**.

Each accessible cell represents a vertex, while valid
movements between neighboring cells represent edges.

Instead of constructing an adjacency list explicitly,
neighboring cells are calculated using coordinates
and direction vectors.

Since every movement has the same cost, BFS guarantees
the minimum number of moves.

## Grid Representation

The grid uses the following symbols:

| Symbol | Description |
|---|---|
| `S` | Starting position |
| `E` | Exit or destination |
| `#` | Obstacle |
| `.` | Accessible cell |

Example grid:

    S..#
    .#..
    ..#E
    ....

## Direction Vectors

Movement is allowed in four directions:

| Direction | Row Change | Column Change |
|---|---:|---:|
| Up | -1 | 0 |
| Down | 1 | 0 |
| Left | 0 | -1 |
| Right | 0 | 1 |

The neighboring cell is calculated as:

$$
newRow = row + dr
$$

$$
newCol = col + dc
$$

Diagonal movement is not allowed in this implementation.

## Algorithm Steps

1. Determine the number of rows and columns.
2. Locate the starting position.
3. Add the starting coordinates to the queue.
4. Initialize the number of steps to zero.
5. Remove the first cell from the queue.
6. Check whether the current cell is the exit.
7. Calculate the neighboring coordinates.
8. Check whether each neighboring cell is valid.
9. Add valid unvisited cells to the queue.
10. Repeat until the exit is reached or the queue is empty.

If no valid path exists, the algorithm returns `-1`.

## Cell Validation

A neighboring cell is accepted only when:

- Its row index is within the grid boundaries.
- Its column index is within the grid boundaries.
- It does not contain an obstacle.
- It has not already been visited.

These conditions prevent invalid movements and repeated
processing.

## Implementation Details

### `bfs_grid(grid)`

The function receives a rectangular grid and returns
the minimum number of steps required to reach the exit.

Each queue element contains three values:

    (row, column, steps)

The visited set stores previously discovered coordinates.

## Main Variables

| Variable | Description |
|---|---|
| `grid` | Two-dimensional grid |
| `rows` | Number of rows |
| `cols` | Number of columns |
| `queue` | FIFO queue |
| `visited` | Previously discovered cells |
| `r`, `c` | Current coordinates |
| `dr`, `dc` | Direction offsets |
| `nr`, `nc` | Neighboring coordinates |
| `steps` | Number of movements |

## Worked Example

    S..#
    .#..
    ..#E
    ....

One possible shortest path is:

    (0, 0)
    (0, 1)
    (0, 2)
    (1, 2)
    (1, 3)
    (2, 3)

The path contains five movements.

**Output:**

    5

## Complexity Analysis

Let:

- **R** - number of rows.
- **C** - number of columns.

| Complexity | Value |
|---|---|
| Time Complexity | O(R × C) |
| Space Complexity | O(R × C) |

Each cell is visited at most once, and four neighboring
positions are examined for each visited cell.

## Advantages

- Guarantees the shortest path on uniform-cost grids.
- Does not require explicit graph construction.
- Supports obstacles.
- Simple coordinate-based implementation.

## Limitations

- All movements must have equal cost.
- Diagonal movements are not supported.
- Returns the path length rather than the complete path.
- Requires a nonempty rectangular grid.

## Applications

- Maze solving
- Game pathfinding
- Robot navigation
- Warehouse navigation
- Map exploration
- Grid-based simulations

## Technologies

- Python 3
- collections.deque
- Lists
- Tuples
- Sets

## How to Run

    python BFS_on_Grid.py

## Conclusion

BFS on a grid demonstrates how a two-dimensional
environment can be treated as an implicit graph.

By combining FIFO traversal with coordinate validation,
the algorithm efficiently determines the minimum number
of movements required to reach a destination.

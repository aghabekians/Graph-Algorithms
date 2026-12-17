from collections import deque


def bfs_grid(grid):
    rows = len(grid)
    cols = len(grid[0])

    queue = deque()
    visited = set()

    for i in range(rows):
        for j in range(cols):
            if grid[i][j] == 'S':
                queue.append((i, j, 0))
                visited.add((i, j))

    directions = [
        (-1, 0),
        (1, 0),
        (0, -1),
        (0, 1)
    ]

    while queue:
        r, c, steps = queue.popleft()

        if grid[r][c] == 'E':
            return steps

        for dr, dc in directions:
            nr = r + dr
            nc = c + dc

            if 0 <= nr < rows and 0 <= nc < cols:
                if grid[nr][nc] != '#' and (nr, nc) not in visited:
                    visited.add((nr, nc))
                    queue.append((nr, nc, steps + 1))

    return -1


grid = [
    'S..#',
    '.#..',
    '..#E',
    '....'
]

print(bfs_grid(grid))

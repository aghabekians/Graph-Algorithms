def floyd_warshall(matrix):
    n = len(matrix)

    dist = [row[:] for row in matrix]

    for k in range(n):

        for i in range(n):

            for j in range(n):

                new_dist = dist[i][k] + dist[k][j]

                if new_dist < dist[i][j]:
                    dist[i][j] = new_dist

    return dist


inf = float('inf')

matrix = [
    [0,   4,   5,   inf],
    [inf, 0,   -2,  inf],
    [inf, inf, 0,   3],
    [inf, inf, inf, 0]
]

dist = floyd_warshall(matrix)

if any(dist[i][i] < 0 for i in range(len(dist))):
    print("Negative cycle")
else:
    for row in dist:
        print(row)

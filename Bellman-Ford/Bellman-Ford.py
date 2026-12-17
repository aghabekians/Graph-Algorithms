def bellman_ford(nodes, edges, start):
    dist = {node: float('inf') for node in nodes}
    dist[start] = 0

    for i in range(len(nodes) - 1):

        for u, v, weight in edges:

            if dist[u] != float('inf'):

                if dist[u] + weight < dist[v]:
                    dist[v] = dist[u] + weight

    for u, v, weight in edges:

        if dist[u] != float('inf'):

            if dist[u] + weight < dist[v]:
                return None

    return dist


nodes = ['A', 'B', 'C', 'D']

edges = [
    ('A', 'B', 4),
    ('A', 'C', 5),
    ('B', 'C', -2),
    ('C', 'D', 3)
]

dist = bellman_ford(nodes, edges, 'A')

if dist is None:
    print("Negative cycle")
else:
    print(dist)

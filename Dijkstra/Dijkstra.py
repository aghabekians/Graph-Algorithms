import heapq


def dijkstra(graph, start):
    dist = {node: float('inf') for node in graph}
    dist[start] = 0

    queue = [(0, start)]

    while queue:
        d, node = heapq.heappop(queue)

        if d != dist[node]:
            continue

        for next_node, weight in graph[node]:
            new_dist = d + weight

            if new_dist < dist[next_node]:
                dist[next_node] = new_dist

                heapq.heappush(queue, (new_dist, next_node))

    return dist


graph = {
    'A': [('B', 4), ('C', 1)],
    'B': [('D', 1)],
    'C': [('B', 2), ('D', 5)],
    'D': []
}

print(dijkstra(graph, 'A'))

from collections import deque


def bfs(graph, start):
    queue = deque([start])
    dist = {start: 0}
    order = []

    while queue:
        node = queue.popleft()
        order.append(node)

        for next_node in graph[node]:
            if next_node not in dist:
                dist[next_node] = dist[node] + 1
                queue.append(next_node)

    return order, dist


graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}

order, dist = bfs(graph, 'A')

print(order)
print(dist)

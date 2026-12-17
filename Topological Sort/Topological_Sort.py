def top_sort(graph):
    state = {node: 0 for node in graph}
    order = []

    def go(node):
        state[node] = 1

        for next_node in graph[node]:

            if state[next_node] == 1:
                raise ValueError("Graph has a cycle")

            if state[next_node] == 0:
                go(next_node)

        state[node] = 2
        order.append(node)

    for node in graph:
        if state[node] == 0:
            go(node)

    return order[::-1]


graph = {
    'A': ['B', 'C'],
    'B': ['D'],
    'C': ['D', 'E'],
    'D': ['F'],
    'E': ['F'],
    'F': []
}

print(top_sort(graph))

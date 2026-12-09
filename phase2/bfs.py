from collections import deque

# bfs.py
def bfs(graph, start):
    if start not in graph:
        print("Song not found.")
        return []

    visited = {start}
    queue = deque([start])
    order = []

    while queue:
        current = queue.popleft()
        print(current, end=" ")
        order.append(current)

        for neighbour in graph[current]:
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(neighbour)

    return order

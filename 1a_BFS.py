from collections import deque
def bfs(graph, start):
    visited = set()
    queue = deque([start])

    while queue:
        vertex = queue.popleft()

        if vertex not in visited:
            print(vertex, end="")
            visited.add(vertex)

        for neighbor in graph[vertex]:
            if neighbor not in visited:
                queue.append(neighbor)

graph= {
    'A':['B','C'],
    'B':['A','D', 'F'],
    'C':['A','E'],
    'D':['B','E'],
    'E':['D','C'],
    'F':['B'],
    }
print("BFS Traversal from node 'A':")
bfs(graph, 'A')
 

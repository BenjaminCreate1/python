def dfs(graph,vertex, visited = None):
    if visited is None:
        visited = set()

    print(vertex, end="")
    visited.add(vertex)

    for neighbor in graph[vertex]:
        if neighbor not in visited:
            dfs(graph, neighbor, visited)

graph= {
    'A':['B','C'],
    'B':['A','D', 'F'],
    'C':['A','E'],
    'D':['B','E'],
    'E':['D','C'],
    'F':['B'],
    }

print("DFS Traversal from node 'A':")
dfs(graph, 'A')



    

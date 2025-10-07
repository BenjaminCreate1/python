import itertools

def path_cost(matrix, path):
    """Calculate total cost of a path using the adjacency matrix."""
    cost = 0
    for i in range(len(path) - 1):
        src = path[i]
        dest = path[i + 1]
        weight = matrix[src][dest]
        if weight == 0:  # 0 means no direct path
            return float('inf')
        cost += weight
    return cost

def find_shortest_path(matrix, start, end):
    n = len(matrix)
    all_nodes = list(range(n))
    
    # Intermediate nodes (excluding start and end)
    intermediate_nodes = [i for i in all_nodes if i != start and i != end]

    min_cost = float('inf')
    best_path = None

    # Try all permutations of intermediate nodes
    for perm in itertools.permutations(intermediate_nodes):
        full_path = [start] + list(perm) + [end]
        cost = path_cost(matrix, full_path)
        if cost < min_cost:
            min_cost = cost
            best_path = full_path

    return best_path, min_cost

# Example adjacency matrix
#    A   B   C   D
# A [0,  1,  4,  0]
# B [0,  0,  2,  5]
# C [0,  0,  0,  1]
# D [0,  0,  0,  0]
matrix = [
    [0, 1, 4, 0],  # A
    [0, 0, 2, 5],  # B
    [0, 0, 0, 1],  # C
    [0, 0, 0, 0]   # D
]

start = 0  # A
end = 3    # D

# Find the shortest path
path, cost = find_shortest_path(matrix, start, end)

# Display result
if cost < float('inf'):
    node_names = ['A', 'B', 'C', 'D']
    readable_path = ' -> '.join(node_names[i] for i in path)
    print(f"Shortest path: {readable_path}")
    print(f"Minimum cost: {cost}")
else:
    print("No valid path found.")

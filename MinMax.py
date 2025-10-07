def minmax(branch, depth, is_maximizing):
    # Base case: if at a leaf node
    if depth == 0 or type(branch) is int:
        return branch

    # MAX player
    if is_maximizing:
        best = float('-inf')
        for child in branch:
            val = minmax(child, depth - 1, False)
            best = max(best, val)
        return best
    # MIN player
    else:
        best = float('inf')
        for child in branch:
            val = minmax(child, depth - 1, True)
            best = min(best, val)
        return best


# Example game tree (each list is a subtree)
game_tree = [
    [3, 5, 2],
    [9, 1, 7],
    [4, 6, 8]
]

depth = 2  # Height of tree (MAX → MIN → leaves)
best_value = minmax(game_tree, depth, True)
print(f"Best outcome for MAX: {best_value}")


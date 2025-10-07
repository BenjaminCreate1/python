import random

# Example objective function (can be changed)
def f(x):
    return -1 * (x - 3)**2 + 10  # Maximum at x=3, f(x)=10

def hill_climb(steps=100, step_size=0.1):
    # Start from a random position
    current_x = random.uniform(-10, 10)
    current_fx = f(current_x)

    print(f"Starting at x = {current_x:.4f}, f(x) = {current_fx:.4f}")

    for i in range(steps):
        # Check neighbors
        neighbors = [current_x + step_size, current_x - step_size]
        neighbor_fx = [f(n) for n in neighbors]

        # Find the best neighbor
        max_fx = max(neighbor_fx)
        if max_fx > current_fx:
            # Move to the better neighbor
            best_index = neighbor_fx.index(max_fx)
            current_x = neighbors[best_index]
            current_fx = max_fx
            print(f"Step {i+1}: Moved to x = {current_x:.4f}, f(x) = {current_fx:.4f}")
        else:
            # No better neighbor found
            print(f"Step {i+1}: No improvement, stopping.")
            break

    print("\nBest found solution:")
    print(f"x = {current_x:.4f}, f(x) = {current_fx:.4f}")
    return current_x, current_fx

# Run the algorithm
hill_climb(steps=50, step_size=0.01)

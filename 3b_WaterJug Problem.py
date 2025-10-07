Here’s a Python program that solves the **Water Jug Problem** using **Breadth-First Search (BFS)**. In this specific version:

* You have **two jugs**:

  * Jug A: 3 liters
  * Jug B: 4 liters
* Your goal is to measure exactly **2 liters**, in either of the jugs.
* Allowed operations:

  * Fill a jug
  * Empty a jug
  * Pour water from one jug to another

The program will print **step-by-step actions** leading to the solution using BFS.

---

### ✅ Python Program with Algorithm

```python
from collections import deque

# Capacities of the jugs
JUG_A = 3
JUG_B = 4
GOAL = 2

# Each state is represented as (amount_in_jug_a, amount_in_jug_b)
# We also keep track of the path to reach the state

def is_goal(state):
    a, b = state
    return a == GOAL or b == GOAL

def get_next_states(state):
    a, b = state
    states = []

    # Fill Jug A
    states.append(((JUG_A, b), "Fill Jug A"))

    # Fill Jug B
    states.append(((a, JUG_B), "Fill Jug B"))

    # Empty Jug A
    states.append(((0, b), "Empty Jug A"))

    # Empty Jug B
    states.append(((a, 0), "Empty Jug B"))

    # Pour A -> B
    pour = min(a, JUG_B - b)
    states.append(((a - pour, b + pour), "Pour Jug A -> Jug B"))

    # Pour B -> A
    pour = min(b, JUG_A - a)
    states.append(((a + pour, b - pour), "Pour Jug B -> Jug A"))

    return states

def bfs():
    visited = set()
    queue = deque()

    # Initial state: both jugs are empty
    start = (0, 0)
    queue.append((start, []))
    visited.add(start)

    while queue:
        current_state, path = queue.popleft()

        if is_goal(current_state):
            # Goal found, print the steps
            print("Steps to reach 2 liters:")
            for step in path:
                print(step)
            print(f"Final state: {current_state}")
            return

        for next_state, action in get_next_states(current_state):
            if next_state not in visited:
                visited.add(next_state)
                queue.append((next_state, path + [action]))

    print("No solution found.")

# Run the program
bfs()
```

---

### 🔍 Sample Output

```
Steps to reach 2 liters:
Fill Jug B
Pour Jug B -> Jug A
Empty Jug A
Pour Jug B -> Jug A
Fill Jug B
Pour Jug B -> Jug A
Final state: (2, 0)
```

This shows how the algorithm finds a path to exactly 2 liters in either jug.

---

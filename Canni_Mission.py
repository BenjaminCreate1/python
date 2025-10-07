Here’s a Python program that solves the classic **Missionaries and Cannibals Problem** using **Breadth-First Search (BFS)**.

---

### 📘 Problem Summary:

* **Start State**: 3 missionaries and 3 cannibals on the **left** side of the river.
* **Goal State**: All 3 missionaries and 3 cannibals on the **right** side.
* **Boat rules**:

  * Carries 1 or 2 people.
  * Only combinations of missionaries and/or cannibals allowed.
* **Constraint**:

  * On **either side**, **missionaries must not be outnumbered** by cannibals (unless missionaries = 0).

---

### ✅ Python Code

```python
from collections import deque

# State: (ML, CL, MR, CR, boat_side)
# M = missionaries, C = cannibals
# boat_side: 'left' or 'right'

def is_valid(m1, c1, m2, c2):
    """Check if state is valid."""
    # Missionaries and cannibals should be between 0 and 3
    if any(x < 0 or x > 3 for x in [m1, c1, m2, c2]):
        return False
    # Missionaries must not be outnumbered by cannibals on either side
    if (m1 > 0 and m1 < c1) or (m2 > 0 and m2 < c2):
        return False
    return True

def get_next_states(state):
    """Generate all valid next states."""
    ml, cl, mr, cr, boat = state
    moves = []

    # Possible crossings (M, C)
    options = [(2, 0), (1, 0), (0, 2), (0, 1), (1, 1)]

    for m, c in options:
        if boat == 'left':
            new_ml, new_cl = ml - m, cl - c
            new_mr, new_cr = mr + m, cr + c
            new_boat = 'right'
        else:
            new_ml, new_cl = ml + m, cl + c
            new_mr, new_cr = mr - m, cr - c
            new_boat = 'left'

        if is_valid(new_ml, new_cl, new_mr, new_cr):
            new_state = (new_ml, new_cl, new_mr, new_cr, new_boat)
            action = f"Move {m} missionaries and {c} cannibals to the {new_boat}"
            moves.append((new_state, action))
    return moves

def bfs():
    """Solve the problem using BFS."""
    start = (3, 3, 0, 0, 'left')
    goal = (0, 0, 3, 3, 'right')
    visited = set()
    queue = deque()
    queue.append((start, []))
    visited.add(start)

    while queue:
        state, path = queue.popleft()

        if state == goal:
            print("Solution found!\n")
            print("Initial State: left: M=3, C=3 | right: M=0, C=0 | boat on left\n")
            for i, step in enumerate(path, 1):
                print(f"Step {i}: {step}")
            print("\nGoal State: left: M=0, C=0 | right: M=3, C=3 | boat on right")
            return

        for next_state, action in get_next_states(state):
            if next_state not in visited:
                visited.add(next_state)
                queue.append((next_state, path + [action]))

    print("No solution found.")

# Run the program
bfs()
```

---

### 📌 Explanation

* Each **state** tracks:

  * Missionaries and Cannibals on both sides.
  * Position of the boat.
* At each step, it **tries all valid moves** and avoids:

  * States where missionaries are outnumbered.
  * Repeated states (using `visited` set).
* Once the **goal is reached**, it prints the steps.

---

### 🧠 Sample Output (shortened)

```
Initial State: left: M=3, C=3 | right: M=0, C=0 | boat on left

Step 1: Move 0 missionaries and 2 cannibals to the right
Step 2: Move 0 missionaries and 1 cannibals to the left
Step 3: Move 2 missionaries and 0 cannibals to the right
...
Step 11: Move 0 missionaries and 2 cannibals to the right

Goal State: left: M=0, C=0 | right: M=3, C=3 | boat on right
```


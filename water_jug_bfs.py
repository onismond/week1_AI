### Author: Onismond

from collections import deque

def water_jug_bfs(capacity_a, capacity_b, target):

    # Initial state: both jugs are empty
    initial_state = (0, 0)

    # Queue stores states and their paths
    queue = deque([(initial_state, [initial_state])])

    # Keep track of visited states
    visited = {initial_state}

    while queue:
        (a, b), path = queue.popleft()

        # Check if target has been reached
        if a == target or b == target:
            print("Solution found!")
            print("\nSequence of state transitions:")

            for i, state in enumerate(path):
                print(f"Step {i}: {state}")

            return path

        # Generate all possible next states
        next_states = [
            (capacity_a, b),  # Fill jug A
            (a, capacity_b),  # Fill jug B
            (0, b),           # Empty jug A
            (a, 0),           # Empty jug B
            # Pour A into B
            (a - min(a, capacity_b - b),
             b + min(a, capacity_b - b)),
            # Pour B into A
            (a + min(b, capacity_a - a),
             b - min(b, capacity_a - a))
        ]

        # Explore unvisited states
        for state in next_states:
            if state not in visited:
                visited.add(state)
                queue.append((state, path + [state]))

    print("No solution exists.")
    return None


# Jug capacities and target quantity
capacity_a = 4
capacity_b = 3
target = 2

# Run BFS
water_jug_bfs(capacity_a, capacity_b, target)

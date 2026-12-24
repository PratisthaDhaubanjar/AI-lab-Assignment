# 8_puzzle
from collections import deque

# Initial and goal states
initial = (1, 2, 3, 4, 0, 6, 7, 5, 8)
goal = (1, 2, 3, 4, 5, 6, 7, 8, 0)

# Successor function
def successor(state):
    result = []
    pos = state.index(0)
    row, col = divmod(pos, 3)

    moves = [
        (-1, 0, "Up"),
        (1, 0, "Down"),
        (0, -1, "Left"),
        (0, 1, "Right")
    ]

    for dr, dc, action in moves:
        r, c = row + dr, col + dc

        if 0 <= r < 3 and 0 <= c < 3:
            new_pos = r * 3 + c
            new_state = list(state)

            new_state[pos], new_state[new_pos] = (
                new_state[new_pos], new_state[pos]
            )

            result.append((tuple(new_state), action))

    return result


# BFS Search Algorithm
def bfs_search():
    queue = deque([(initial, [])])
    visited = {initial}

    while queue:
        state, path = queue.popleft()

        if state == goal:
            return path

        for new_state, action in successor(state):
            if new_state not in visited:
                visited.add(new_state)
                queue.append(
                    (new_state, path + [(action, new_state)])
                )

    return None


# Display output
result = bfs_search()

print("8 PUZZLE PROBLEM")
print("=" * 45)

if result is not None:
    print("Initial State:")

    for i in range(0, 9, 3):
        print(initial[i:i+3])

    for step, (action, state) in enumerate(result, 1):
        print("\nStep:", step, "| Move:", action)

        for i in range(0, 9, 3):
            print(state[i:i+3])

    print("\nTotal moves:", len(result))
    print("Goal reached successfully!")
else:
    print("No solution found.")

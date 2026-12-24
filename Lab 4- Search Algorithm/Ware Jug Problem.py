# Water Jug problem
from collections import deque

# Step 1: Initial and Goal State
start = (0, 0)
goal = 2

# Step 2: Successor Function
def successor(state):
    x, y = state

    t1 = min(x, 3-y)
    t2 = min(y, 4-x)

    states = [
        ((4, y), "Fill 4L jug"),
        ((x, 3), "Fill 3L jug"),
        ((0, y), "Empty 4L jug"),
        ((x, 0), "Empty 3L jug"),
        ((x-t1, y+t1), "Pour 4L to 3L"),
        ((x+t2, y-t2), "Pour 3L to 4L")
    ]

    return [(s, a) for s, a in states
            if s != (x, y)]


# Step 3: BFS Search Algorithm
def bfs():
    queue = deque([(start, [])])
    visited = {start}

    while queue:
        state, path = queue.popleft()

        if state[0] == goal:
            return path

        for new_state, action in successor(state):
            x, y = new_state

            if 0 <= x <= 4 and 0 <= y <= 3:
                if new_state not in visited:
                    visited.add(new_state)
                    queue.append(
                        (new_state, path + [(action, new_state)])
                    )

    return None


# Step 4: Display Output
solution = bfs()

print("WATER JUG PROBLEM")
print("=" * 65)
print(f"{'Step':<8}{'4L Jug':<15}{'3L Jug':<15}{'Action'}")
print("-" * 65)

print(f"{0:<8}{0:<15}{0:<15}Initial State")

if solution is not None:
    for i, (action, state) in enumerate(solution, 1):
        x, y = state
        print(f"{i:<8}{x:<15}{y:<15}{action}")

    print("-" * 65)
    print("Total moves:", len(solution))
    print("Goal reached successfully!")
else:
    print("No solution found.")


## Output
  WATER JUG PROBLEM
=================================================================
Step    4L Jug         3L Jug         Action
-----------------------------------------------------------------
0       0              0              Initial State
1       4              0              Fill 4L jug
2       1              3              Pour 4L to 3L
3       1              0              Empty 3L jug
4       0              1              Pour 4L to 3L
5       4              1              Fill 4L jug
6       2              3              Pour 4L to 3L
-----------------------------------------------------------------
Total moves: 6
Goal reached successfully!

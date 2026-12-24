# Missionaries and Cannibals problem
from collections import deque

# Initial and Goal States
start = (3, 3, 0)
goal = (0, 0, 1)

# Production Rules
moves = [(1,0), (2,0), (0,1), (0,2), (1,1)]


# State Validation
def is_valid(m, c):
    mr, cr = 3-m, 3-c

    if m < 0 or c < 0 or m > 3 or c > 3:
        return False

    if m > 0 and c > m:
        return False

    if mr > 0 and cr > mr:
        return False

    return True


# Successor Function
def successor(state):
    m, c, boat = state
    states = []

    for dm, dc in moves:
        if boat == 0:
            new = (m-dm, c-dc, 1)
        else:
            new = (m+dm, c+dc, 0)

        if is_valid(new[0], new[1]):
            states.append(new)

    return states


# BFS Search Algorithm
def bfs():
    queue = deque([(start, [start])])
    visited = {start}

    while queue:
        state, path = queue.popleft()

        if state == goal:
            return path

        for new_state in successor(state):
            if new_state not in visited:
                visited.add(new_state)
                queue.append((new_state, path + [new_state]))

    return None


# Main Program
solution = bfs()


# Display Output
print("MISSIONARIES AND CANNIBALS PROBLEM")
print("=" * 65)
print(f"{'Step':<8}{'Left Bank':<18}{'Right Bank':<18}{'Boat'}")
print("-" * 65)

if solution is not None:
    for i, (m, c, boat) in enumerate(solution):
        print(f"{i:<8}{f'M={m}, C={c}':<18}"
              f"{f'M={3-m}, C={3-c}':<18}"
              f"{'Left' if boat == 0 else 'Right'}")

    print("-" * 65)
    print("Total moves:", len(solution)-1)
    print("Goal reached successfully!")
else:
    print("No solution found.")


## Output
MISSIONARIES AND CANNIBALS PROBLEM
=================================================================
Step    Left Bank         Right Bank        Boat
-----------------------------------------------------------------
0       M=3, C=3          M=0, C=0          Left
1       M=3, C=1          M=0, C=2          Right
2       M=3, C=2          M=0, C=1          Left
3       M=3, C=0          M=0, C=3          Right
4       M=3, C=1          M=0, C=2          Left
5       M=1, C=1          M=2, C=2          Right
6       M=2, C=2          M=1, C=1          Left
7       M=0, C=2          M=3, C=1          Right
8       M=0, C=3          M=3, C=0          Left
9       M=0, C=1          M=3, C=2          Right
10      M=1, C=1          M=2, C=2          Left
11      M=0, C=0          M=3, C=3          Right
-----------------------------------------------------------------
Total moves: 11
Goal reached successfully!

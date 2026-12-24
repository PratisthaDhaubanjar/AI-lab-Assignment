# Man, lion, Goat and Cabbage problem
from collections import deque

initial_state = (0, 0, 0, 0)
goal_state = (1, 1, 1, 1)

# Production rules
rules = [
    (-1, "Man crosses alone"),
    (0, "Man takes Lion"),
    (1, "Man takes Goat"),
    (2, "Man takes Cabbage")
]

# State validation
def is_valid(state):
    f, l, g, c = state

    if l == g and f != l:
        return False

    if g == c and f != g:
        return False

    return True


# Successor function
def successor(state):
    next_states = []
    f, l, g, c = state

    for item, action in rules:
        new_state = list(state)
        new_state[0] = 1 - f

        if item != -1:
            if state[item + 1] != f:
                continue

            new_state[item + 1] = 1 - f

        new_state = tuple(new_state)

        if is_valid(new_state):
            next_states.append((new_state, action))

    return next_states


# BFS Search Algorithm
def bfs_search():
    queue = deque([(initial_state, [])])
    visited = {initial_state}

    while queue:
        state, path = queue.popleft()

        if state == goal_state:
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

print("MAN, LION, GOAT AND CABBAGE PROBLEM")
print("=" * 105)

print(f"{'Step':<8}{'Farmer':<15}{'Lion':<15}"
      f"{'Goat':<15}{'Cabbage':<15}{'Action':<25}")

print("-" * 105)

print(f"{0:<8}{'Left':<15}{'Left':<15}"
      f"{'Left':<15}{'Left':<15}{'Initial State':<25}")

if result is not None:

    for i, (action, state) in enumerate(result, 1):

        positions = [
            "Right" if x == 1 else "Left"
            for x in state
        ]

        f, l, g, c = positions

        print(f"{i:<8}{f:<15}{l:<15}"
              f"{g:<15}{c:<15}{action:<25}")

    print("-" * 105)
    print("Total moves:", len(result))
    print("Goal reached successfully!")

else:
    print("No solution found.")


##Output
MAN, LION, GOAT AND CABBAGE PROBLEM
=========================================================================================================
Step    Farmer         Lion           Goat           Cabbage        Action                   
---------------------------------------------------------------------------------------------------------
0       Left           Left           Left           Left           Initial State            
1       Right          Left           Right          Left           Man takes Goat           
2       Left           Left           Right          Left           Man crosses alone        
3       Right          Right          Right          Left           Man takes Lion           
4       Left           Right          Left           Left           Man takes Goat           
5       Right          Right          Left           Right          Man takes Cabbage        
6       Left           Right          Left           Right          Man crosses alone        
7       Right          Right          Right          Right          Man takes Goat           
---------------------------------------------------------------------------------------------------------
Total moves: 7
Goal reached successfully!

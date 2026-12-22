# x and y are sizes of rooms
import random
x = 10
y = 10

print(x)
print(y)

# Generate random room conditions
num = random.randint(0,1)
print(num)

room = [[random.randint(0,1)
         for i in range(y)]
         for j in range(x)]

print("Initial Room Condition:")
for row in room:
    print(row)

# Initialize the position of vacuum cleaner
vx = random.randint(0,x-1)
vy = random.randint(0,y-1)

print("Initialize the position of vacuum cleaner", (vy,vx))

# Initialize cleaning cost
cost = 0

# Vacuum cleaning operation
for i in range(x):
    for j in range(y):

        # Sensing
        percept = room[vx][vy]

        # Condition-action
        if percept == 1:
            print("Cleaning room:", (vy,vx))

            # Clean the room
            cost += 2
            room[vx][vy] = 0

        else:
            print("Room already clean:", (vy,vx))

        # Move to next cell
        vy += 1

        if vy == y:
            vy = 0
            vx += 1

        if vx == x:
            vx = 0

# Display final room condition
print("\nFinal Room Condition:")
for row in room:
    print(row)

print("\nTotal Cleaning Cost:", cost)
print("All rooms are clean!")


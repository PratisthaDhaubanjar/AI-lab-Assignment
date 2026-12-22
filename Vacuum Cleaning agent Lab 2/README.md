**Vacuum Cleaning Agent**
**1. Theory**
A vacuum cleaning agent is an intelligent agent that senses the condition of a room and performs cleaning actions when dirt is detected.

**2. Working Principle**
- The room is represented using a 10×10 matrix.
- 0 represents a clean room and 1 represents a dirty room.
- The vacuum cleaner starts at a random position.
- It senses the room condition.
- If the room is dirty, it cleans the room and increases the cleaning cost by 2.
- It moves to the next cell and continues until all rooms are checked.

**3. Output**
Room already clean: (0, 1)
Cleaning room: (1, 1)
Room already clean: (2, 1)
Room already clean: (3, 1)
Room already clean: (4, 1)
Room already clean: (5, 1)
Room already clean: (6, 1)
Room already clean: (7, 1)
Room already clean: (8, 1)
Cleaning room: (9, 1)
Room already clean: (0, 2)
Cleaning room: (1, 2)
Cleaning room: (2, 2)
Room already clean: (3, 2)
Room already clean: (4, 2)
Room already clean: (5, 2)
Room already clean: (6, 2)
Room already clean: (7, 2)
Cleaning room: (8, 2)
Room already clean: (9, 2)
Room already clean: (0, 3)
Cleaning room: (1, 3)
Room already clean: (2, 3)
Room already clean: (3, 3)
Cleaning room: (4, 3)
Room already clean: (5, 3)
Room already clean: (6, 3)
Cleaning room: (7, 3)
Cleaning room: (8, 3)
Cleaning room: (9, 3)
Room already clean: (0, 4)
Cleaning room: (1, 4)
Cleaning room: (2, 4)
Cleaning room: (3, 4)
Room already clean: (4, 4)
Room already clean: (5, 4)
Cleaning room: (6, 4)
Cleaning room: (7, 4)
Room already clean: (8, 4)
Cleaning room: (9, 4)
Cleaning room: (0, 5)
Room already clean: (1, 5)
Room already clean: (2, 5)

Final Room Condition:
[0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
[0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
[0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
[0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
[0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
[0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
[0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
[0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
[0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
[0, 0, 0, 0, 0, 0, 0, 0, 0, 0]

Total Cleaning Cost: 86
All rooms are clean!

**4. Conclusion**
Thus, the vacuum cleaning agent was successfully implemented using Python. It senses the room condition, cleans dirty rooms, and calculates the total cleaning cost.

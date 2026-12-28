from collections import deque

def is_valid(m, c):

    if not (0 <= m <= 3 and 0 <= c <= 3):
        return False

    left_safe = (m == 0 or m >= c)

    right_m = 3 - m
    right_c = 3 - c

    right_safe = (right_m == 0 or right_m >= right_c)

    return left_safe and right_safe

def solve():

    start = (3, 3, 0)
    goal = (0, 0, 1)

    moves = [
        (1, 0),
        (2, 0),
        (0, 1),
        (0, 2),
        (1, 1)
    ]

    queue = deque([(start, [start])])
    visited = {start}

    while queue:

        (m, c, boat), path = queue.popleft()

        if (m, c, boat) == goal:
            return path

        for dm, dc in moves:

            if boat == 0:
                new_state = (m - dm, c - dc, 1)
            else:
                new_state = (m + dm, c + dc, 0)

            nm, nc, _ = new_state

            if is_valid(nm, nc) and new_state not in visited:

                visited.add(new_state)
                queue.append((new_state, path + [new_state]))

    return None

solution = solve()

if solution:

    print("Solution:")

    for step, state in enumerate(solution):
        side = "Left" if state[2] == 0 else "Right"

        print("Step", step, ":", state, "| Boat:", side)

else:
    print("No solution found")

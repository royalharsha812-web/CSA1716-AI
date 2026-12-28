from collections import deque

def water_jug(cap_a, cap_b, target):

    start = (0, 0)
    queue = deque([(start, [start])])
    visited = {start}

    while queue:
        (a, b), path = queue.popleft()

        if a == target or b == target:
            return path

        next_states = [
            (cap_a, b),
            (a, cap_b),
            (0, b),
            (a, 0)
        ]

        pour = min(a, cap_b - b)
        next_states.append((a - pour, b + pour))

        pour = min(b, cap_a - a)
        next_states.append((a + pour, b - pour))

        for state in next_states:
            if state not in visited:
                visited.add(state)
                queue.append((state, path + [state]))

    return None

capacity_a = 4
capacity_b = 3
target = 2

solution = water_jug(capacity_a, capacity_b, target)

if solution:
    print("Steps (Jug A, Jug B):")
    for step, state in enumerate(solution):
        print("Step", step, ":", state)
else:
    print("Target cannot be measured")

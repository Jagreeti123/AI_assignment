from collections import deque

def get_neighbors(state):
    neighbors = []
    index = state.index(0)
    row, col = divmod(index, 3)

    moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    for dr, dc in moves:
        new_row = row + dr
        new_col = col + dc

        if 0 <= new_row < 3 and 0 <= new_col < 3:
            new_index = new_row * 3 + new_col
            new_state = list(state)

            new_state[index], new_state[new_index] = (
                new_state[new_index], new_state[index]
            )

            neighbors.append(tuple(new_state))

    return neighbors


def solve(start, goal):
    queue = deque([(start, [])])
    visited = {start}

    while queue:
        state, path = queue.popleft()

        if state == goal:
            return path + [state]

        for neighbor in get_neighbors(state):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [state]))

    return None


start = tuple(map(int, input("Enter initial state (9 numbers): ").split()))
goal = (1, 2, 3, 4, 5, 6, 7, 8, 0)

solution = solve(start, goal)

if solution:
    print("Solution found in", len(solution) - 1, "moves:")
    for state in solution:
        for i in range(0, 9, 3):
            print(state[i:i+3])
        print()
else:
    print("No solution exists.")

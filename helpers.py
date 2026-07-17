from environment import COSTS

MOVES = [(-1, 0), (1, 0), (0, -1), (0, 1)]  # Up, Down, Left, Right


def is_valid_position(grid, position):
    row, col = position

    if row < 0 or row >= len(grid):
        return False

    if col < 0 or col >= len(grid[0]):
        return False

    return grid[row][col] != "#"


def get_neighbors(grid, position):
    row, col = position
    neighbors = []

    for move_row, move_col in MOVES:
        new_position = (row + move_row, col + move_col)

        if is_valid_position(grid, new_position):
            neighbors.append(new_position)

    return neighbors


def cell_cost(grid, position):
    row, col = position
    return COSTS[grid[row][col]]


def calculate_path_cost(grid, path):
    if not path:
        return float("inf")

    total_cost = 0

    # We skip the start cell because the robot does not pay to stand there initially.
    for position in path[1:]:
        total_cost += cell_cost(grid, position)

    return total_cost


def reconstruct_path(parent, goal):
    path = []
    current = goal

    while current is not None:
        path.append(current)
        current = parent[current]

    path.reverse()
    return path


def closest_goal(position, goals, heuristic_function):
    return min(goals, key=lambda goal: heuristic_function(position, goal))
#get the nearest goal according to the heuristic function 
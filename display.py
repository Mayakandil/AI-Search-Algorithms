# display.py

def print_grid(grid):
    for row in grid:
        print(" ".join(row))


def print_path_on_grid(grid, path):
    copied_grid = [row[:] for row in grid]

    for row, col in path:
        if copied_grid[row][col] not in ["S", "E"]:
            copied_grid[row][col] = "*"

    for row in copied_grid:
        print(" ".join(row))


def print_result(title, grid, path, cost, expanded_nodes):
    print("\n" + "=" * 50)
    print(title)
    print("=" * 50)

    if not path:
        print("No path found.")
        return

    print("Path:", path)
    print("Total cost:", cost)
    print("Expanded nodes:", expanded_nodes)
    print("\nPath on grid:")
    print_path_on_grid(grid, path)

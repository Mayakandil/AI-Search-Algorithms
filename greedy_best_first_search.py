import heapq
from helpers import get_neighbors, reconstruct_path, calculate_path_cost


def greedy_best_first_search(grid, start, goals, heuristic):
    """
    Greedy Best-First Search uses only h(n).
    It always chooses the node that looks closest to the goal.
    It does NOT care about the cost already paid.
    """

    priority_queue = []
    heapq.heappush(priority_queue, (0, start))

    parent = {start: None}
    visited = set()
    expanded_nodes = 0

    while priority_queue:
        current_h, current = heapq.heappop(priority_queue)

        if current in visited:
            continue

        visited.add(current)
        expanded_nodes += 1

        if current in goals:
            path = reconstruct_path(parent, current)
            return path, calculate_path_cost(grid, path), expanded_nodes

        for neighbor in get_neighbors(grid, current):
            if neighbor not in visited and neighbor not in parent:
                parent[neighbor] = current
                best_h = min(heuristic(neighbor, goal) for goal in goals)
                heapq.heappush(priority_queue, (best_h, neighbor))

    return [], float("inf"), expanded_nodes

# a_star_search.py

import heapq
from helpers import get_neighbors, reconstruct_path, calculate_path_cost, cell_cost


def a_star_search(grid, start, goals, heuristic):
    """
    A* Search uses:
        g(n) = real cost from start to current node
        h(n) = estimated cost from current node to goal
        f(n) = g(n) + h(n)

    A* chooses the node with the smallest f(n).
    """

    priority_queue = []
    start_h = min(heuristic(start, goal) for goal in goals) 
    # start heuristic --> calculates the heuristic fromt he start to the closest goal 
    heapq.heappush(priority_queue, (start_h, start))

    parent = {start: None}
    cost_so_far = {start: 0} # dict stores real cost from start 
    visited = set()
    expanded_nodes = 0

    while priority_queue:
        current_f, current = heapq.heappop(priority_queue)

        if current in visited:
            continue

        visited.add(current)
        expanded_nodes += 1

        if current in goals:
            path = reconstruct_path(parent, current)
            return path, calculate_path_cost(grid, path), expanded_nodes

        for neighbor in get_neighbors(grid, current):
            new_cost = cost_so_far[current] + cell_cost(grid, neighbor)

            if neighbor not in cost_so_far or new_cost < cost_so_far[neighbor]:
                cost_so_far[neighbor] = new_cost
                parent[neighbor] = current

                best_h = min(heuristic(neighbor, goal) for goal in goals)
                # calcs the heuristic from this neighbor to the closest goal 
                priority = new_cost + best_h
                heapq.heappush(priority_queue, (priority, neighbor))

    return [], float("inf"), expanded_nodes

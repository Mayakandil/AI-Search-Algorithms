# main.py

from environment import GRID, START, GOALS
from heuristics import manhattan_distance, euclidean_distance
from greedy_best_first_search import greedy_best_first_search
from a_star_search import a_star_search
from display import print_grid, print_result


def run_all_tests():
    print("Original Grid:")
    print_grid(GRID)

    # Greedy using h1
    path, cost, expanded = greedy_best_first_search(
        GRID, START, GOALS, manhattan_distance
    )
    print_result("Greedy Best-First Search using h1: Manhattan", GRID, path, cost, expanded)

    # A* using h1
    path, cost, expanded = a_star_search(
        GRID, START, GOALS, manhattan_distance
    )
    print_result("A* Search using h1: Manhattan", GRID, path, cost, expanded)

    # A* using h2
    path, cost, expanded = a_star_search(
        GRID, START, GOALS, euclidean_distance
    )
    print_result("A* Search using h2: Euclidean", GRID, path, cost, expanded)


if __name__ == "__main__":
    run_all_tests()

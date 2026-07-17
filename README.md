# Informed Search Algorithms on a Weighted Grid

A Python implementation and comparison of **Greedy Best-First Search** and **A\* Search** in a weighted 2D grid environment.

The project demonstrates how informed search algorithms use heuristic functions to guide a robot from a start cell to an exit while avoiding walls and accounting for different terrain costs.

## Features

- Greedy Best-First Search using Manhattan distance
- A\* Search using Manhattan distance
- A\* Search using Euclidean distance
- Weighted terrain with different movement costs
- Wall and boundary checking
- Path reconstruction and total-cost calculation
- Comparison of path cost and expanded nodes
- Console visualization of the selected path

## Grid Symbols

| Symbol | Meaning | Movement Cost |
|---|---|---:|
| `S` | Start | 1 |
| `E` | Exit / goal | 1 |
| `.` | Clear path | 1 |
| `s` | Sandy terrain | 3 |
| `r` | Rocky terrain | 5 |
| `#` | Wall / blocked cell | Not traversable |

The starting cell is not included in the final path cost because the robot does not pay a movement cost before it starts moving.

## Algorithms

### Greedy Best-First Search

Greedy Best-First Search selects the node with the lowest heuristic value:

```text
f(n) = h(n)
```

It often reaches the goal quickly, but it is not guaranteed to find the lowest-cost path because it ignores the cost already paid.

### A\* Search

A\* selects the node with the lowest combined real and estimated cost:

```text
f(n) = g(n) + h(n)
```

- `g(n)`: actual cost from the start to the current node
- `h(n)`: estimated cost from the current node to the nearest goal

Because A\* considers terrain costs, it is more suitable for weighted environments.

## Heuristics

### Manhattan Distance

```text
h(n) = |row1 - row2| + |column1 - column2|
```

This heuristic matches the available movements because the robot can only move up, down, left, and right.

### Euclidean Distance

```text
h(n) = sqrt((row1 - row2)^2 + (column1 - column2)^2)
```

This represents the straight-line distance between two cells. It remains admissible here, although it is usually less informed than Manhattan distance for four-directional movement.

## Project Structure

```text
informed-search-project/
├── main.py                         # Runs all algorithm experiments
├── environment.py                  # Grid, start, goals, and terrain costs
├── helpers.py                      # Neighbor, cost, and path utilities
├── heuristics.py                   # Manhattan and Euclidean heuristics
├── greedy_best_first_search.py     # Greedy search implementation
├── a_star_search.py                # A* search implementation
├── display.py                      # Console output and path visualization
├── analysis_report.md              # Detailed algorithm analysis
├── requirements.txt                # Dependency information
├── .gitignore                      # Files excluded from Git
└── LICENSE                         # MIT License
```

## Requirements

- Python 3.8 or later
- No external Python packages are required

## Installation and Usage

1. Clone the repository:

```bash
git clone https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
cd YOUR-REPOSITORY
```

2. Run the project:

```bash
python3 main.py
```

On Windows, you may use:

```bash
python main.py
```

## Example Output

The program prints:

- The original grid
- The path returned by each search configuration
- The total path cost
- The number of expanded nodes
- A copy of the grid with the path marked using `*`

Example:

```text
==================================================
A* Search using h1: Manhattan
==================================================
Path: [(0, 0), ..., (6, 6)]
Total cost: 16
Expanded nodes: 35
```

## Changing the Environment

Edit `environment.py` to change:

- The grid layout
- The start position
- One or more goal positions
- Terrain movement costs

Coordinates use the following format:

```python
(row, column)
```

For example:

```python
START = (0, 0)
GOALS = [(6, 6)]
```

## Current Experiment Results

For the included grid:

| Algorithm | Heuristic | Path Cost | Expanded Nodes |
|---|---|---:|---:|
| Greedy Best-First Search | Manhattan | 16 | 13 |
| A\* Search | Manhattan | 16 | 35 |
| A\* Search | Euclidean | 16 | 35 |

These values are specific to the current grid and tie-breaking behavior of Python's priority queue.

## Possible Improvements

- Add more grid scenarios and automated tests
- Support diagonal movement
- Add multiple start positions
- Create a graphical interface using Tkinter or Pygame
- Measure runtime and memory usage
- Export results to CSV
- Add additional heuristics

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.

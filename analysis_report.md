# Project 2: Informed Search Implementation

## 1. Problem Formulation

### Environment

The environment is a 2D grid. Each cell represents a terrain type.

| Symbol | Meaning | Cost |
|---|---|---|
| S | Start | 1 |
| E | Exit / Goal | 1 |
| . | Clear path | 1 |
| s | Sandy path | 3 |
| r | Rocky path | 5 |
| # | Wall | Blocked |

### Initial State

The robot starts at:

```python
START = (0, 0)
```

### Goal State

The robot must reach:

```python
GOALS = [(6, 6)]
```

### Actions

The robot can move in four directions:

```
Up, Down, Left, Right
```

The robot cannot move outside the grid or into walls.

---

## 2. Heuristic Design

### h1: Manhattan Distance

```
h1(n) = |current_row - goal_row| + |current_col - goal_col|
```

This heuristic is suitable because the robot only moves up, down, left, and right.

### h2: Euclidean Distance

```
h2(n) = sqrt((current_row - goal_row)^2 + (current_col - goal_col)^2)
```

This heuristic measures the straight-line distance from the current cell to the goal.

---

## 3. Admissibility Proof

A heuristic is admissible if it never overestimates the true cost to reach the goal.

### Why h1 is admissible

The Manhattan distance counts the minimum number of moves required if there were no walls. Since the cheapest movement cost is 1, the real path cost cannot be less than the Manhattan distance. Walls and expensive terrain can only increase the real cost.

Therefore, h1 never overestimates.

### Why h2 is admissible

The Euclidean distance is the straight-line distance to the goal. In a grid where movement is only up, down, left, and right, the real path is always at least as long as the straight-line distance.

Therefore, h2 never overestimates.

---

## 4. Algorithms Implemented

### Greedy Best-First Search

Greedy uses:

```
f(n) = h(n)
```

It chooses the node that looks closest to the goal.

### A* Search

A* uses:

```
f(n) = g(n) + h(n)
```

Where:

```
g(n) = real cost from start to current node
h(n) = estimated cost from current node to goal
```

A* is better for weighted terrain because it considers the real movement cost.

---

## 5. Performance Analysis

### Greedy vs A*

Greedy can fail to find the optimal path because it only looks at h(n). It may move toward the goal quickly but pass through expensive rocky or sandy cells.

A* succeeds because it balances:

```
g(n): cost already paid
h(n): estimated remaining cost
```

So even if a path looks longer, A* may choose it if it has lower total cost.

### A* h1 vs A* h2

Manhattan usually expands fewer nodes in this problem because it better matches the movement rules. The robot cannot move diagonally, so Manhattan gives a more accurate estimate.

Euclidean is still admissible, but it is usually less informed because it assumes straight-line movement.

---

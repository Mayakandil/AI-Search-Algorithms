# Cell meanings:
# S = Start =1
# E = Exit / Goal =1
# . = Clear path, cost 1
# s = Sandy path, cost 3
# r = Rocky path, cost 5
# # = Wall / blocked cell

GRID = [
    ["S", ".", ".", "r", ".", ".", "."],
    ["#", "#", ".", "r", ".", "#", "."],
    [".", ".", ".", "r", ".", "#", "."],
    [".", "#", "#", "#", ".", "s", "."],
    [".", ".", ".", ".", ".", "s", "."],
    [".", "#", "r", "r", "r", "s", "."],
    [".", ".", ".", ".", ".", ".", "E"],
]

START = (0, 0)
GOALS = [(6, 6)]

COSTS = {
    "S": 1,
    "E": 1,
    ".": 1,
    "s": 3,
    "r": 5,
    "#": float("inf"),
}

def manhattan_distance(position, goal):
    """
    h1: Manhattan Distance
    Used because the robot only moves up, down, left, and right.
    """
    row1, col1 = position
    row2, col2 = goal
    return abs(row1 - row2) + abs(col1 - col2)


def euclidean_distance(position, goal):
    """
    h2: Euclidean Distance
    Straight-line distance between the current cell and goal cell. 
    can move diagonaly as if the robot can fly 
    """
    row1, col1 = position
    row2, col2 = goal
    return ((row1 - row2) ** 2 + (col1 - col2) ** 2) ** 0.5
# {diffrence of the row )squared + diffrence of the coloumn squared } sqrt the answer 

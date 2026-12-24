import numpy as np

def manhattan_distance(x: list, y: list) -> float:
    """
    Returns the Manhattan distance as a Python float.
    """
    # Write code here
    X = np.array(x)
    Y = np.array(y)

    X1 = np.abs(X - Y)
    return np.sum(X1)
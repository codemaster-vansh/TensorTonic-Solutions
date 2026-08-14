import numpy as np

def sigmoid(x):
    """
    Vectorized sigmoid function.
    """
    arr = np.array(x,dtype=np.float64)

    res = np.exp(-arr)

    
    return 1/(1 + res)
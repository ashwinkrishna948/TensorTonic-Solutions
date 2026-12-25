import numpy as np

def cross_entropy_loss(y_true: list[int], y_pred: list[list[float]]) -> float:
    """
    Returns the mean multiclass cross-entropy loss as a Python float.
    """
    prod = 1.0
    n = len(y_true)
    for i in range(n):
        prod*=y_pred[i][y_true[i]]
    return -(np.log(prod)/n)    
    pass
import numpy as np

def sigmoid(x: list | float) -> np.ndarray | float:
    """
    Returns the sigmoid value for a scalar or each element of a list.
    """
    x1 = np.asarray(x , dtype=float)
    den = 1 + np.exp(-x1)
    return 1/den
    pass
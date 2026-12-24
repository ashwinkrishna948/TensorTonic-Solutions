import numpy as np

def tanh(x: list) -> np.ndarray:
    """
    Returns a NumPy array with the same shape as x.
    """
    x1 = np.asarray(x,dtype=float)
    a = np.exp(x1)
    b = np.exp(-x1)
    num = a-b
    den = a+b
    return num/den 
    pass
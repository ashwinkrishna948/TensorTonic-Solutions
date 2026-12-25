import math
import numpy as np

def gelu(x: list) -> np.ndarray:
    """
    Returns a NumPy array with the same shape as x.
    """
    x = np.asarray(x,dtype=float)
    erf_vec = np.vectorize(math.erf)
    return 0.5*x*(1.0+erf_vec(x/np.sqrt(2.0)))
    pass
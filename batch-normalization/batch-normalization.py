import numpy as np

def batch_norm_forward(x: list, gamma: list, beta: list, eps: float = 1e-5) -> np.ndarray:
    """
    Returns a NumPy array with the same shape as x.
    """
    x = np.asarray(x, dtype=float)
    gamma = np.asarray(gamma, dtype=float)
    beta = np.asarray(beta, dtype=float)
    
    if x.ndim == 2:
      axes = 0
    elif x.ndim == 4:
      axes = (0, 2, 3)
      gamma = gamma.reshape(1, -1, 1, 1)
      beta = beta.reshape(1, -1, 1, 1)
    else:
      raise ValueError("Expected 2D or 4D input")
    
    mean = x.mean(axis=axes, keepdims=True)
    var = x.var(axis=axes, keepdims=True, ddof=0)  # ddof=0 is population variance
    frac = (x - mean) / np.sqrt(var + eps)
    return gamma * frac + beta
    pass
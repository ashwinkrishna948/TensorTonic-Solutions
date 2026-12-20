import numpy as np 
def linear_layer_forward(X: list, W: list, b: list) -> list:
    """
    Returns the affine transformation for every input row.
    """
    x = np.asarray(X , dtype = float)
    w = np.asarray(W , dtype = float)
    B = np.asarray(b , dtype = float)
    return (x @ w + B).tolist() 
    pass
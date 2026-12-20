import numpy as np 
def linear_layer_forward(X: list, W: list, b: list) -> list:
    """
    Returns the affine transformation for every input row.
    """
    return ((np.asarray(X , dtype = float) @ np.asarray(W , dtype = float)) + np.asarray(b , dtype = float)).tolist()
    
    pass
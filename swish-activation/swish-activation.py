import numpy as np

def swish(x: list) -> np.ndarray:
    """
    Returns a NumPy array with the same shape as x.
    """
    def apply(x:list) -> list:
        if isinstance(x , list):
            return [apply(i) for i in x ]
        if x >= 0:
            return x*(np.exp(x)/(np.exp(x)+1))
        return x/(1+np.exp(-x))    
    return np.array(apply(x))
    pass
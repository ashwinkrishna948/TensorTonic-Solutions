import numpy as np

def ema_calc(ema: np.ndarray, values: list[float], alpha: float, i: int = 1) -> None:
    if i >= len(values):
        return
    ema[i] = ema[i - 1] + alpha * (values[i] - ema[i - 1])
    ema_calc(ema, values, alpha, i + 1)
    
def exponential_moving_average(values: list, alpha: float) -> list:
    """
    Returns the exponential moving average at every position.
    """
    # Write code here
    n=len(values)
    ema = np.empty(n,dtype=float)
    ema[0] = values[0]
    ema_calc(ema,values,alpha)
    #for t in range(1,n):
    #    ema[t] = alpha*values[t] + (1 - alpha)*ema[t-1]
    return ema    
    pass
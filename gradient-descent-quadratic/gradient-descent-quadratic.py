def gradient_descent_quadratic(a: float, b: float, c: float, x0: float, lr: float, steps: int) -> float:
    """
    Returns the final scalar x after the requested iterations.
    """
    x = x0
    while steps > 0:
        grad = 2.0*a*x + b
        x = x - lr*grad
        steps-=1
    return x    
    pass
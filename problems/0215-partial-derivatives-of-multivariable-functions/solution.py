# Cell 1
import numpy as np

def compute_partial_derivatives(func_name: str, point: tuple[float, ...]) -> tuple[float, ...]:
    x = point[0]
    y = point[1]
    
    if (len(point) == 3): 
        z = point[2]
    if (func_name == "poly2d"):
        dfx = 2*x*y + y**2
        dfy = x**2 + 2*x*y
        return (dfx, dfy)
    if (func_name == "exp_sum"):
        dfxy = np.exp(x+y)
        return (dfxy,)
    if (func_name == "product_sin"):
        dfx = np.sin(y)
        dfy = x*np.cos(y)
        return (dfx, dfy)
    if (func_name == "poly3d"):
        dfx = 2*x*y
        dfy = x**2 + z**2
        dfz = 2*y*z
        return (dfx, dfy, dfz)
    if (func_name == "squared_error"):
        dfx = 2*(x-y)
        dfy = -2*(x-y)
        return (dfx, dfy)
# Cell 1
import numpy as np

def outer(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    a_new = a[:, None] #converts into 2D array with a column
    b_new = b[None, :] #converts into 2D array with a row
    outer_product = a_new*b_new 
    return outer_product
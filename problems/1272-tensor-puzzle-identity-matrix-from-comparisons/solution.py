# Cell 1
import numpy as np

def eye(n: int) -> np.ndarray:
    i = np.arange(n)
    bool_arr = (i[:, None] == i[None,:])
    I = bool_arr.astype(float)
    return I
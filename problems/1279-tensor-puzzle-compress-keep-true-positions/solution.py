# Cell 1
import numpy as np

def compress(g: np.ndarray, v: np.ndarray) -> np.ndarray:
    """Pack v[g] into the front of a zero vector of length len(v)."""
    n_false = 0
    n = v.shape[0]
    u = np.array([])
    for index,i in enumerate(g):
        if (i == True):
            u = np.append(u, v[index])
        if (i == False):
            n_false += 1
    u = np.append(u, [0]*n_false)
    return u
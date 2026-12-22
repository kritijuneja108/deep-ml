# Cell 1
import numpy as np

def cumsum(a: np.ndarray) -> np.ndarray:
    """Inclusive cumulative sum of 1-D array a without np.cumsum."""
    n = a.shape[0]
    i = np.arange(n)
    L = (i[:,None] >= i[None,:]).astype(a.dtype)
    return L @ a
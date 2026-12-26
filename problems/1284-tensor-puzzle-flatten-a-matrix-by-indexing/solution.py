# Cell 1
import numpy as np

def flatten(A: np.ndarray) -> np.ndarray:
    m,n = A.shape
    t = np.arange(m*n)
    return np.array(A[t//n,t%n])
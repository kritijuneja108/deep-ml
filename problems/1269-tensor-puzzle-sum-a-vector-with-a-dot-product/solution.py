# Cell 1
import numpy as np

def vector_sum(a: np.ndarray) -> float:
    s =  a.shape[0]
    b = np.arange(s, dtype = float) * 0.0 + 1.0
    sum = a @ b
    return float(sum)
# Cell 1
import numpy as np

def diff(a: np.ndarray) -> np.ndarray:
    n = a.shape[0]
    b = np.array([], dtype = float)
    b = np.append(b,a[0])
    for i in range(1,n):
        b = np.append(b, (a[i] - a[i-1]))
        i+=1
    return b
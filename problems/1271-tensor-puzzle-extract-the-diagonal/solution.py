# Cell 1
import numpy as np

def diag(A: np.ndarray) -> np.ndarray:
    m,n = A.shape
    diagonal = []
    for i in range(0,m):
        x = A[i][i]
        diagonal.append(x)
        i+=1
    return diagonal
# Cell 1
import numpy as np
#i>j --> 0
#i<=j --> 1
def triu_ones(n: int) -> np.ndarray:
    a = np.ones((n,n))
    for i in range(0,n):
        for j in range(0,n):
            if (i>j):
                a[i][j] = 0
            j+=1
        i+=1
    return a
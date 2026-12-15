# Cell 1
import numpy as np
def scalar_multiply(matrix: list[list[int|float]], scalar: int|float) -> list[list[int|float]]:
    a = np.array(matrix)
    m,n = a.shape
    b = np.empty((m,n), dtype = a.dtype)
    for i in range(0,m):
        for x in range(0,n):
            b[i,x] = a[i,x] * scalar
            x+=1
        i+=1
    return b

scalar_multiply([[1, 2], [3, 4]],2)
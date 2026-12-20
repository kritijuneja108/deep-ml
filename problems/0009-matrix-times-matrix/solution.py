# Cell 1
import numpy as np
def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    A = np.array(a)
    m,n = A.shape[0], A.shape[1]
    B = np.array(b)
    p,q = B.shape[0], B.shape[1]
    
    if (n == p):
       c = (A@B).tolist()
       return c
    else:
        return -1

print(matrixmul([[1,2,3],[2,3,4],[5,6,7]],[[3,2,1],[4,3,2],[5,4,3]]))
# Cell 1
import numpy as np
def transpose_matrix(a:list[list[int|float]]):
    A = np.array(a)
    m,n = A.shape
    M = int(m)
    N = int(n)
    B = np.empty((N,M), dtype = A.dtype)
    for i in range(0,M):
        for x in range(0,N):
            B[x,i] = A[i,x] 
            x+=1
        i+=1
    return B
    
transpose_matrix([[1, 2, 3], [4, 5, 6]])
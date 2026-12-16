# Cell 1
import numpy as np
def reshape_matrix(a: list[list[int|float]], new_shape: tuple[int, int]) -> list[list[int|float]]:
    A = np.array(a)
    m,n = A.shape
    r = new_shape[0]
    c = new_shape[1]
    if (m*n == r*c):
        new_matrix = np.reshape(A, (r,c))
        reshaped_matrix = new_matrix.tolist()
        return reshaped_matrix
    else:
        return []
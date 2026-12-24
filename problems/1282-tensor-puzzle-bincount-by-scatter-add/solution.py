# Cell 1
import numpy as np

def bincount(a: np.ndarray, n_bins: int) -> np.ndarray:
    """Count occurrences of 0..n_bins-1 in integer array a."""
    bins = np.arange(n_bins)
    eq_mat = bins[:, None] == a[None, :] #one hot encoding of a 
    c = eq_mat.sum(axis = 1)
    return c
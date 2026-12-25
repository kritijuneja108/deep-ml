# Cell 1
import numpy as np

def scatter_add(values: np.ndarray, indices: np.ndarray, n_bins: int) -> np.ndarray:
    possible_bins = np.arange(n_bins)
    bool_mask = possible_bins[:, None] == indices[None, :]
    out = (bool_mask * values).sum(axis =1)
    return out
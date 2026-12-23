# Cell 1
import numpy as np

def sequence_mask(values: np.ndarray, lengths: np.ndarray) -> np.ndarray:
    """Zero out positions j >= lengths[i] in each row i."""
    n = values.shape[1]
    positions = np.arange(n)
    lengths = lengths[:, None]
    positions = positions[None, :]
    bool_mask = positions < lengths
    f_arr = values * bool_mask
    return f_arr
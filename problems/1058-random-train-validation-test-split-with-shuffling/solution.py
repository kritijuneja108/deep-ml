# Cell 1
import numpy as np

def random_split(data: np.ndarray, train_frac: float, validation_frac: float, seed: int = 123) -> list:
    #shuffling the dataset
    n,d = data.shape
    new_data = data[np.random.default_rng(seed).permutation(n)]
    train_end = int(n * train_frac)
    validation_end = train_end + int(n * validation_frac)
    #splitting the dataset
    train = new_data[:train_end]
    validation = new_data[train_end:validation_end]
    test = new_data[validation_end:]
    return [train, validation, test]
    
random_split(np.arange(20).reshape(10, 2), 0.7, 0.1)
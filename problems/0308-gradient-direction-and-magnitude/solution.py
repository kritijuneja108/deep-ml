# Cell 1
import numpy as np

def gradient_direction_magnitude(gradient: list) -> dict:
    x = gradient[0]
    if (len(gradient) == 1):
        mag = np.sqrt(x**2)
        dir = [np.nan_to_num(x/mag, nan = 0.0)]
        d_dir = [-dir[0]]
    if (len(gradient) == 2):
        y = gradient[1]
        mag = np.sqrt(x**2 + y**2)
        dir = np.nan_to_num([x/mag, y/mag], nan = 0.0)
        d_dir = [-dir[0], -dir[1]]
    if (len(gradient) == 3):
        y = gradient[1]
        z = gradient[2]
        mag = np.sqrt(x**2 + y**2+ z**2)
        dir = np.nan_to_num([x/mag, y/mag, z/mag], nan = 0.0)
        d_dir = [-dir[0], -dir[1], -dir[2]]
    
    return {'magnitude': mag, 'direction': dir, 'descent_direction': d_dir}
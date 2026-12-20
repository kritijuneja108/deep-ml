# Cell 1
import numpy as np

def calculate_dot_product(vec1, vec2):
    n = vec1.shape[0]
    
    dot_product = 0
    for i in range(0,n):
        dot_product += (vec1[i])*(vec2[i])
        i+=1
        
    return dot_product
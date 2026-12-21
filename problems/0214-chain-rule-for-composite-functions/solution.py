# Cell 1
import numpy as np

def compute_chain_rule_gradient(functions: list[str], x: float) -> float:
    gx = x
    hx = 1
    rev_functions = list(reversed(functions))
    for i in rev_functions:    
        if (i == "square"):
            gdx = 2*gx
            gx = gx**2
        if (i == "sin"):
            gdx = np.cos(gx)
            gx = np.sin(gx)
        if (i == "exp"):
            gdx = np.exp(gx)
            gx = np.exp(gx)
        if (i == "log"):
            gdx = 1/gx
            gx = np.log(gx)
        hx *= gdx
           
    return float (hx)

result = compute_chain_rule_gradient(['sin', 'square'], 1.0)
print(f"{result:.6f}")
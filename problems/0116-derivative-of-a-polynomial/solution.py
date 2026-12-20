# Cell 1
def poly_term_derivative(c: float, x: float, n: float) -> float:
    #poly_term = c * x^n
    C = c*n
    Var = x**(n-1)
    Out = C*Var
    return Out
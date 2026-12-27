import numpy as np
def best_slope(xs, ys):
    n = len(xs)
    m = 0
    lr = 0.01
    iter = 1
    while iter <= 1000:
        sq_error = 0
        d_error = 0
        for i in range(n):
            y_pred = m*xs[i]
            d_error += xs[i]*(y_pred - ys[i])
            sq_error += (y_pred - ys[i])**2
        cost_fnx = sq_error/n
        gradient = (2*d_error)/n
        m = m -lr*gradient
        iter += 1
    return m

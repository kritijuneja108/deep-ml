def step(position, slope, step_size):
    next_step = 0
    if (slope<0):
        next_step = position - 1*(slope*step_size)
    elif (slope>0):
        next_step = position - 1*(slope*step_size)
    else:
        next_step = position + 0
    return next_step

def ternary_set(n):
    if n<1: raise ValueError('N >= 1 required')
    values=[0]; power=1
    while power<n:
        values += [x+power for x in values if x+power<n]
        power*=3
    return tuple(sorted(x+1 for x in values))

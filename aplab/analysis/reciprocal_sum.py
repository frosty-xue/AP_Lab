from math import fsum

def reciprocal_sum(values):
    return fsum(1/x for x in set(values))

import random

def random_set(n,density,seed=42):
    if n<1 or not 0<=density<=1: raise ValueError('invalid N or density')
    return tuple(sorted(random.Random(seed).sample(range(1,n+1),round(n*density))))

def bernoulli_prefix(n,density,seed=42):
    rng=random.Random(seed)
    return tuple(x for x in range(1,n+1) if rng.random()<density)

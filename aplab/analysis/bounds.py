from math import exp,log

def illustrative_bound(n,c=.5,epsilon=.5,C=1):
    if n<1 or min(c,epsilon,C)<=0: raise ValueError('positive parameters required')
    return min(1,C*exp(-c*log(n)**epsilon))

from math import log

def score(gain,parent_size,child_size,penalty):
    return gain-penalty*log(parent_size/child_size)

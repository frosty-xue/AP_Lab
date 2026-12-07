from time import perf_counter
from .base import BaseSolver,finish
from aplab.domain.progression import progressions
from aplab.generators.ternary import ternary_set

class BruteForceSolver(BaseSolver):
    def solve(self,c):
        start=perf_counter(); deadline=start+c.time_limit
        if c.n>24: raise ValueError('暴力枚举限制 N ≤ 24')
        best=sum(1<<(x-1) for x in ternary_set(c.n)); nodes=0
        edges=[sum(1<<(x-1) for x in ap) for ap in progressions(c.n,c.k)]
        for mask in range(1<<c.n):
            if perf_counter()>=deadline: break
            nodes+=1
            if mask.bit_count()>best.bit_count() and not any(mask&e==e for e in edges): best=mask
        done=nodes==1<<c.n
        return finish('Brute Force',c,[i+1 for i in range(c.n) if best>>i&1],best.bit_count() if done else c.n,start,'OPTIMAL' if done else 'TIME_LIMIT',nodes)

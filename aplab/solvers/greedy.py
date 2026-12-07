import random
from time import perf_counter
from .base import BaseSolver,finish
from aplab.domain.progression import masks_by_vertex
from aplab.generators.ternary import ternary_set

class GreedySolver(BaseSolver):
    def solve(self,c):
        if c.n>1500: raise ValueError('贪心限制 N ≤ 1500')
        start=perf_counter(); deadline=start+c.time_limit; rng=random.Random(c.seed)
        idx=masks_by_vertex(c.n,c.k); best=ternary_set(c.n); trials=0; timeout=False
        for t in range(c.restarts):
            order=list(range(1,c.n+1))
            if t==1: order.reverse()
            elif t>1: rng.shuffle(order)
            mask=0; selected=[]
            for x in order:
                if perf_counter()>=deadline: timeout=True; break
                m=mask|(1<<(x-1))
                if not any(m&e==e for e in idx[x]): mask=m; selected.append(x)
            if len(selected)>len(best): best=tuple(selected)
            trials+=1
            if timeout: break
        return finish('Greedy',c,best,c.n,start,'TIME_LIMIT' if timeout else 'FEASIBLE',note=f'尝试轮数: {trials}')

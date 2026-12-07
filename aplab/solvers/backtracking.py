from time import perf_counter
from .base import BaseSolver,finish
from aplab.domain.progression import masks_by_vertex
from aplab.generators.ternary import ternary_set

class BacktrackingSolver(BaseSolver):
    def solve(self,c):
        if c.n>150: raise ValueError('回溯限制 N ≤ 150')
        start=perf_counter(); deadline=start+c.time_limit
        idx=masks_by_vertex(c.n,c.k); best=sum(1<<(x-1) for x in ternary_set(c.n)); nodes=0
        # DFS frontier retains valid upper bounds even on timeout.
        stack=[(1,0,0)]
        while stack and perf_counter()<deadline:
            i,mask,size=stack.pop(); nodes+=1
            if size+c.n-i+1<=best.bit_count(): continue
            if size>best.bit_count(): best=mask
            if i>c.n: continue
            stack.append((i+1,mask,size))
            next_mask=mask|(1<<(i-1))
            if not any(next_mask&e==e for e in idx[i]): stack.append((i+1,next_mask,size+1))
        bound=max([best.bit_count()]+[s+c.n-i+1 for i,m,s in stack])
        return finish('Backtracking',c,[i+1 for i in range(c.n) if best>>i&1],bound,start,'TIME_LIMIT' if stack else 'OPTIMAL',nodes)

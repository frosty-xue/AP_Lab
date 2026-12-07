from time import perf_counter
from math import floor
from .base import BaseSolver,finish
from aplab.domain.progression import progressions
from aplab.generators.ternary import ternary_set

class CPSATSolver(BaseSolver):
    def solve(self,c):
        from ortools.sat.python import cp_model
        if c.n>500: raise ValueError('CP-SAT 限制 N ≤ 500')
        start=perf_counter(); model=cp_model.CpModel(); x=[model.NewBoolVar(f'x{i}') for i in range(1,c.n+1)]
        for ap in progressions(c.n,c.k): model.Add(sum(x[i-1] for i in ap)<=c.k-1)
        model.Maximize(sum(x)); initial=ternary_set(c.n); hint=set(initial)
        for i,v in enumerate(x,1): model.AddHint(v,int(i in hint))
        remaining=c.time_limit-(perf_counter()-start)
        if remaining<=0: return finish('CP-SAT',c,initial,c.n,start,'TIME_LIMIT',note='建模阶段耗尽时间预算')
        solver=cp_model.CpSolver(); solver.parameters.max_time_in_seconds=remaining; solver.parameters.num_search_workers=1; solver.parameters.random_seed=c.seed%(2**31-1)
        status=solver.Solve(model)
        if status in (cp_model.OPTIMAL,cp_model.FEASIBLE):
            selected=[i for i,v in enumerate(x,1) if solver.Value(v)]
            if len(initial)>len(selected): selected=initial
            bound=max(len(selected),min(c.n,floor(solver.BestObjectiveBound()+1e-6)))
            return finish('CP-SAT',c,selected,bound,start,'OPTIMAL' if status==cp_model.OPTIMAL else 'FEASIBLE',solver.NumBranches(),solver.StatusName(status))
        if status==cp_model.UNKNOWN: return finish('CP-SAT',c,initial,c.n,start,'TIME_LIMIT',note='求解器未返回可行解，保留三进制构造')
        raise RuntimeError(f'Unexpected CP-SAT status: {solver.StatusName(status)}')

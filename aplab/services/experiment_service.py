from dataclasses import asdict
from aplab.domain.models import SolverConfig
from aplab.services.solver_service import solve,LIMITS
from aplab.density.engine import density_increment
from aplab.density.budget import DensityConfig
from aplab.generators.ternary import ternary_set
from aplab.generators.random_set import bernoulli_prefix
from aplab.analysis.reciprocal_sum import reciprocal_sum
from aplab.analysis.bounds import illustrative_bound
from aplab.domain.progression import is_ap_free


def solver_benchmark(ns,ks,algorithms,time_limit=1,seed=42):
    rows=[]
    for n in ns:
        for k in ks:
            for name in algorithms:
                if n>LIMITS[name]: continue
                try:
                    r=solve(name,SolverConfig(n,k,time_limit,seed)); rows.append(dict(n=n,k=k,algorithm=name,objective=r.objective,density=r.objective/n,upper_bound=r.upper_bound,status=r.status,seconds=r.elapsed_time,gap=r.gap,nodes=r.explored_nodes))
                except ImportError: rows.append(dict(n=n,k=k,algorithm=name,status='DEPENDENCY_MISSING'))
    return rows


def density_benchmark(n,config=None):
    a=ternary_set(n); rows=[]
    for mode in ('E1','E2','E3','E4'):
        settings=asdict(config or DensityConfig()); settings['mode']=mode
        r=density_increment(range(1,n+1),a,DensityConfig(**settings)); end=r['history'][-1]
        rows.append(dict(n=n,mode=mode,initial_density=len(a)/n,final_density=end['density'],retained=end['retained'],gain=end['density']-len(a)/n,loss=end['loss'],rounds=len(r['history'])-1,evaluations=r['evaluations'],seconds=r['elapsed_time'],stop_reason=r['stop_reason']))
    return rows


def set_experiment(ns,seed=42):
    rows=[]
    for n in ns:
        a={'Full':range(1,n+1),'Powers of 2':tuple(2**i for i in range(n.bit_length())),'Ternary':ternary_set(n),'Random prefix':bernoulli_prefix(n,.3,seed)}
        for name,values in a.items(): rows.append(dict(n=n,kind=name,size=len(values),density=len(values)/n,reciprocal_sum=reciprocal_sum(values),ap_free_3=is_ap_free(values,3)))
    return rows

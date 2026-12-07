import importlib.util
import json
from pathlib import Path
from dataclasses import asdict
from aplab.domain.models import SolverConfig
from aplab.domain.progression import find_progressions
from aplab.generators.ternary import ternary_set
from aplab.generators.random_set import random_set
from aplab.services.solver_service import solve,LIMITS
from aplab.cells.constraint import PolynomialConstraint,PolynomialCell
from aplab.cells.evaluator import evaluate_cell
from aplab.density.engine import density_increment
from aplab.density.budget import DensityConfig
from aplab.services.experiment_service import solver_benchmark,density_benchmark,set_experiment
from aplab.analysis.bounds import illustrative_bound

ROOT=Path(__file__).resolve().parents[1]

def integer(d,key,lo,hi,default=None):
    v=d.get(key,default)
    if type(v) is not int or not lo<=v<=hi: raise ValueError(f'{key}: 请输入 {lo} 至 {hi} 的整数')
    return v

def values(d,n):
    a=d.get('values',[])
    if not isinstance(a,list) or any(type(x) is not int or not 1<=x<=n for x in a): raise ValueError('集合元素必须为 [1,N] 内整数')
    return sorted(set(a))

def dispatch(path,d):
    if path=='/api/status': return {'cp_sat':importlib.util.find_spec('ortools') is not None}
    if path=='/api/saved':
        p=ROOT/'experiments/results/benchmark.json'
        return json.loads(p.read_text(encoding='utf-8')) if p.exists() else {}
    if path=='/api/experiment':
        typ=d['type']; seed=integer(d,'seed',0,2**31-1,42)
        if typ=='solvers':
            ns=d['ns']; ks=d['ks']; algs=d['algorithms']
            if not 1<=len(ns)<=8 or any(type(n) is not int or not 1<=n<=500 for n in ns) or not 1<=len(ks)<=3 or any(type(k) is not int or not 3<=k<=8 for k in ks) or not algs or any(a not in LIMITS for a in algs) or len(ns)*len(ks)*len(algs)>48: raise ValueError('实验参数超出范围（最多 48 次求解）')
            t=float(d.get('time_limit',1));
            if not .05<=t<=5: raise ValueError('单次时间限制 0.05–5 秒')
            return solver_benchmark(ns,ks,algs,t,seed)
        if typ=='density': return density_benchmark(integer(d,'n',1,500,81),DensityConfig(evaluation_budget=integer(d,'budget',1,400,120)))
        if typ=='sets':
            ns=d['ns'];
            if not 1<=len(ns)<=20 or any(type(n) is not int or not 1<=n<=10000 for n in ns): raise ValueError('N 范围 1–10000，最多 20 项')
            return set_experiment(sorted(set(ns)),seed)
        if typ=='bound':
            c=float(d['c']); e=float(d['epsilon']); C=float(d['C'])
            if not .01<=c<=10 or not .01<=e<=3 or not .01<=C<=10: raise ValueError('参数越界')
            return [{'n':round(10**(i/10)),'density':illustrative_bound(10**(i/10),c,e,C)} for i in range(1,81)]
        raise ValueError('未知实验类型')
    n=integer(d,'n',1,1500); k=integer(d,'k',3,20,3)
    if path=='/api/generate':
        kind=d['kind']
        if kind=='ternary': a=ternary_set(n)
        elif kind=='random': a=random_set(n,float(d['density']),integer(d,'seed',0,2**31-1,42))
        elif kind=='full': a=range(1,n+1)
        else: raise ValueError('未知生成方式')
        return {'values':list(a)}
    if path=='/api/detect':
        a=values(d,n); aps=find_progressions(a,k); return {'count':len(aps),'progressions':aps[:500],'truncated':len(aps)>500,'marked':sorted({x for ap in aps for x in ap}),'density':len(a)/n,'size':len(a)}
    if path=='/api/solve':
        name=d['algorithm']; t=float(d.get('time_limit',3))
        if name not in LIMITS or not .05<=t<=30 or n>LIMITS[name]: raise ValueError('算法、规模或时间限制超出范围')
        r=solve(name,SolverConfig(n,k,t,integer(d,'seed',0,2**31-1,42),integer(d,'restarts',1,100,20)))
        return {**asdict(r),'objective':r.objective,'gap':r.gap,'density':r.objective/n}
    if path=='/api/cell':
        layers=d['layers'];
        if not 1<=len(layers)<=8: raise ValueError('支持 1–8 层约束')
        cs=tuple(PolynomialConstraint.parse(x['expression'],x['center'],x['width']) for x in layers)
        return evaluate_cell(PolynomialCell(tuple(range(1,n+1)),cs))
    if path=='/api/density':
        if n>500: raise ValueError('密度增量页面 N ≤ 500')
        a=values(d,n); c=DensityConfig(**d['config'])
        if c.evaluation_budget>600: raise ValueError('页面候选评估预算 ≤ 600')
        r=density_increment(range(1,n+1),a,c); return {**r,'ap_free':not find_progressions(a,k,True),'values':a}
    raise ValueError('未知接口')

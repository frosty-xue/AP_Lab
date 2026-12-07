from math import log
from time import perf_counter
from aplab.cells.candidate import candidates
from .scoring import score
from .budget import DensityConfig


def density_increment(domain,values,config=DensityConfig()):
    start=perf_counter(); region=tuple(sorted(set(domain))); initial=len(region); target=set(values)
    if not region or not target<=set(region): raise ValueError('目标集合必须属于非空初始区域')
    def state(i,p,kind,description,gain=0,sc=0):
        return dict(iteration=i,region=p,size=len(p),count=len(target.intersection(p)),density=len(target.intersection(p))/len(p),retained=len(p)/initial,loss=log(initial/len(p)),kind=kind,constraint=description,gain=gain,score=sc)
    history=[state(0,region,'Initial','初始区域')]; evaluations=0; reason='MAX_ROUNDS'
    for i in range(1,config.max_rounds+1):
        if history[-1]['density']==1: reason='FULL_DENSITY'; break
        if evaluations>=config.evaluation_budget: reason='BUDGET'; break
        current=history[-1]; best=None; best_key=None
        # Distribute a common total budget across rounds so one round cannot consume it all.
        quota=max(1,(config.evaluation_budget-evaluations)//(config.max_rounds-i+1)); used=0
        for kind,desc,p in candidates(region,config.mode):
            evaluations+=1; used+=1
            if len(p)>=config.min_size and len(p)<len(region) and len(p)/len(region)>=config.min_retention and log(initial/len(p))<=config.max_loss:
                gain=len(target.intersection(p))/len(p)-current['density']; sc=score(gain,len(region),len(p),config.penalty)
                if gain>1e-12 and sc>1e-12:
                    key=(sc,len(p),gain)
                    if best_key is None or key>best_key: best_key=key; best=state(i,p,kind,desc,gain,sc)
            if used>=quota or evaluations>=config.evaluation_budget: break
        if best is None: reason='NO_POSITIVE_CANDIDATE'; break
        assert set(best['region'])<set(region) and best['density']>current['density']
        history.append(best); region=best['region']
    return {'history':history,'evaluations':evaluations,'stop_reason':reason,'elapsed_time':perf_counter()-start,'mode':config.mode}

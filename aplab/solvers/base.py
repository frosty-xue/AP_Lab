from abc import ABC,abstractmethod
from time import perf_counter
from aplab.domain.models import SolverResult
from aplab.domain.progression import is_ap_free

class BaseSolver(ABC):
    @abstractmethod
    def solve(self,config): ...


def finish(name,c,selected,bound,start,status,nodes=None,note=''):
    selected=tuple(sorted(selected))
    if not set(selected)<=set(range(1,c.n+1)) or len(selected)!=len(set(selected)) or not is_ap_free(selected,c.k):
        raise AssertionError('求解器产生非法集合')
    if not len(selected)<=bound<=c.n: raise AssertionError('invalid upper bound')
    if bound==len(selected): status='OPTIMAL'
    return SolverResult(name,selected,bound,perf_counter()-start,status,nodes,note)

from dataclasses import dataclass
from math import isfinite
from .progression import validate

@dataclass(frozen=True)
class SolverConfig:
    n: int
    k: int=3
    time_limit: float=3.0
    seed: int=42
    restarts: int=20
    def __post_init__(self):
        validate(self.n,self.k)
        if not isfinite(self.time_limit) or self.time_limit<=0 or self.restarts<1: raise ValueError('时间限制与重启次数必须为正')

@dataclass(frozen=True)
class SolverResult:
    algorithm: str
    selected: tuple[int,...]
    upper_bound: int
    elapsed_time: float
    status: str
    explored_nodes: int|None=None
    note: str=''
    @property
    def objective(self): return len(self.selected)
    @property
    def gap(self): return (self.upper_bound-self.objective)/max(1,self.upper_bound)

from dataclasses import dataclass
from math import isfinite
@dataclass(frozen=True)
class DensityConfig:
    mode:str='E4'
    max_rounds:int=5
    evaluation_budget:int=200
    min_retention:float=.25
    min_size:int=3
    penalty:float=.08
    max_loss:float=3.0
    def __post_init__(self):
        if self.mode not in ('E1','E2','E3','E4') or not 1<=self.max_rounds<=20 or not 1<=self.evaluation_budget<=5000 or self.min_size<1 or not 0<self.min_retention<=1 or not isfinite(self.penalty) or self.penalty<0 or not isfinite(self.max_loss) or self.max_loss<0: raise ValueError('无效密度增量预算')

from dataclasses import dataclass
from fractions import Fraction
from aplab.domain.polynomial import Polynomial,parse_polynomial

@dataclass(frozen=True)
class PolynomialConstraint:
    polynomial: Polynomial
    center: Fraction
    width: Fraction
    expression: str=''
    def __post_init__(self):
        if not 0<=self.width<Fraction(1,2): raise ValueError('宽度必须满足 0 ≤ w < 1/2')
    def coordinate(self,env):
        target=self.polynomial.evaluate(env)+self.center
        b=(target+Fraction(1,2)).__floor__()
        return b if abs(b-target)<=self.width else None
    @classmethod
    def parse(cls,expression,center='0',width='1/8'):
        return cls(parse_polynomial(expression),Fraction(center),Fraction(width),expression)

@dataclass(frozen=True)
class PolynomialCell:
    domain: tuple[int,...]
    constraints: tuple[PolynomialConstraint,...]
    def __post_init__(self):
        for i,c in enumerate(self.constraints,1):
            if not c.polynomial.variables <= {'x',*(f'b{j}' for j in range(1,i))}: raise ValueError(f'第 {i} 层引用了未定义的前序坐标')

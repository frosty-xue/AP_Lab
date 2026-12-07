from dataclasses import dataclass
from fractions import Fraction
import re

@dataclass(frozen=True)
class PolynomialTerm:
    coefficient: Fraction
    powers: tuple[tuple[str,int],...]
    def __post_init__(self):
        if any(not re.fullmatch(r'x|b[1-9][0-9]*',v) or not 0<=p<=6 for v,p in self.powers) or sum(p for v,p in self.powers)>6:
            raise ValueError('变量须为 x 或 b1、b2…，总次数不超过 6')
    def evaluate(self,env):
        value=self.coefficient
        for v,p in self.powers: value*=env[v]**p
        return value

@dataclass(frozen=True)
class Polynomial:
    terms: tuple[PolynomialTerm,...]
    def evaluate(self,env): return sum((t.evaluate(env) for t in self.terms),Fraction(0))
    @property
    def variables(self): return {v for t in self.terms for v,p in t.powers}


def parse_polynomial(expression):
    """Restricted grammar: 1/8*x^2 + 1/5*b1 - 2. No eval."""
    text=expression.replace(' ','').replace('−','-').replace('**','^')
    if not text or len(text)>300: raise ValueError('多项式表达式长度无效')
    pieces=re.findall(r'[+-]?[^+-]+',text)
    if ''.join(pieces)!=text: raise ValueError('无效表达式')
    terms=[]
    for piece in pieces:
        sign=-1 if piece.startswith('-') else 1; piece=piece.lstrip('+-'); coef=Fraction(sign); powers={}
        for factor in piece.split('*'):
            match=re.fullmatch(r'(x|b[1-9][0-9]*)(?:\^([0-9]+))?',factor)
            if match:
                v=match[1]; powers[v]=powers.get(v,0)+int(match[2] or 1)
            elif re.fullmatch(r'[0-9]+(?:/[0-9]+|\.[0-9]+)?',factor): coef*=Fraction(factor)
            else: raise ValueError(f'不支持的因子: {factor}；请使用 1/8*x^2 形式')
        terms.append(PolynomialTerm(coef,tuple(sorted(powers.items()))))
    return Polynomial(tuple(terms))

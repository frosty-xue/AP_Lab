from itertools import product
from fractions import Fraction
from .constraint import PolynomialCell,PolynomialConstraint
from .evaluator import evaluate_cell

GROUPS={'E1':('Interval',),'E2':('Interval','Residue'),'E3':('Interval','Residue','Linear','Quadratic','Cubic'),'E4':('Interval','Residue','Linear','Quadratic','Cubic','Triangular')}

def candidates(region,mode):
    """Round-robin across strategy families; lazy evaluation; deterministic."""
    region=tuple(region); size=len(region)
    def intervals():
        for fraction in (Fraction(3,4),Fraction(1,2),Fraction(1,3),Fraction(2,3)):
            length=max(1,int(size*fraction))
            for start in sorted(set(range(0,size-length+1,max(1,length//4)))|{size-length}):
                p=region[start:start+length]; yield ('Interval',f'{p[0]} ≤ x ≤ {p[-1]}',p)
    def residues():
        for q in range(2,10):
            for r in range(q): yield ('Residue',f'x mod {q} = {r}',tuple(x for x in region if x%q==r))
    def polys(deg,label):
        for q,w,center in product((5,8,7,11,13),(1,2),(0,1,-1)):
            c=PolynomialConstraint.parse(f'1/{q}*x^{deg}',str(Fraction(center,q)),str(Fraction(w,q)))
            p=evaluate_cell(PolynomialCell(region,(c,)))['selected']; yield(label,f'|b1 - x^{deg}/{q} - ({center}/{q})| ≤ {w}/{q}',p)
    def triangular():
        for q,r,w in product((8,5,7,11),(5,7,8),(1,2)):
            cs=(PolynomialConstraint.parse(f'1/{q}*x^2','0',str(Fraction(w,q))),PolynomialConstraint.parse(f'1/{r}*x+1/{r}*b1','0',str(Fraction(w,r))))
            p=evaluate_cell(PolynomialCell(region,cs))['selected']; yield('Triangular',f'|b1-x²/{q}| ≤ {w}/{q}; |b2-(x+b1)/{r}| ≤ {w}/{r}',p)
    streams={'Interval':intervals,'Residue':residues,'Linear':lambda:polys(1,'Linear'),'Quadratic':lambda:polys(2,'Quadratic'),'Cubic':lambda:polys(3,'Cubic'),'Triangular':triangular}
    iters=[iter(streams[s]()) for s in GROUPS[mode]]
    while iters:
        active=[]
        for it in iters:
            try: yield next(it); active.append(it)
            except StopIteration: pass
        iters=active

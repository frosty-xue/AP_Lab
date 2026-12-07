from fractions import Fraction
import pytest
from aplab.domain.polynomial import parse_polynomial
from aplab.cells.constraint import PolynomialCell,PolynomialConstraint
from aplab.cells.evaluator import evaluate_cell

def test_polynomial():
    assert parse_polynomial('1/8*x^2 - 1/5*b1 + 2').evaluate({'x':4,'b1':5})==3

@pytest.mark.parametrize('text',['__import__("os")','x/8','1/0*x','x^7','x++2'])
def test_reject(text):
    with pytest.raises((ValueError,ZeroDivisionError)):parse_polynomial(text)

def test_exact_boundary_and_negative():
    c=PolynomialConstraint.parse('-1/8*x','0','1/8')
    assert c.coordinate({'x':1})==0
    assert c.coordinate({'x':7})==-1
    assert c.coordinate({'x':2}) is None

def test_dependency():
    c=PolynomialConstraint.parse('b1','0','0')
    with pytest.raises(ValueError):PolynomialCell((1,2),(c,))
    with pytest.raises(ValueError):PolynomialConstraint.parse('x','0','1/2')

def test_nested_cell():
    c1=PolynomialConstraint.parse('1/8*x^2','0','1/8');c2=PolynomialConstraint.parse('1/5*x+1/5*b1','0','1/5'); r=evaluate_cell(PolynomialCell(tuple(range(1,41)),(c1,c2)))
    assert set(r['selected'])<=set(r['layers'][0]);assert r['selected']
    for env in r['coordinates']:
        assert abs(env['b1']-Fraction(env['x']**2,8))<=Fraction(1,8)
        assert abs(env['b2']-Fraction(env['x']+env['b1'],5))<=Fraction(1,5)

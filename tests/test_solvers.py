import pytest
from aplab.domain.models import SolverConfig
from aplab.domain.progression import is_ap_free
from aplab.services.solver_service import solve

@pytest.mark.parametrize('n,k',[(1,3),(2,3),(5,3),(10,3),(12,4),(14,5),(16,3),(7,10)])
def test_exact_differential(n,k):
    c=SolverConfig(n,k,5); b=solve('Brute Force',c); r=solve('Backtracking',c); g=solve('Greedy',c)
    assert b.status==r.status=='OPTIMAL' and b.objective==r.objective
    assert g.objective<=b.objective<=g.upper_bound
    assert all(is_ap_free(x.selected,k) for x in (b,r,g))
    if n==10: assert b.objective==5

@pytest.mark.parametrize('name',['Brute Force','Backtracking','Greedy'])
def test_timeout_bound(name):
    r=solve(name,SolverConfig(20,3,.000001)); exact=solve('Backtracking',SolverConfig(20,3,5))
    assert r.objective<=exact.objective<=r.upper_bound
    assert is_ap_free(r.selected,3)

@pytest.mark.parametrize('n,k',[(10,3),(12,4),(14,5)])
def test_cp_sat(n,k):
    pytest.importorskip('ortools')
    c=SolverConfig(n,k,5);r=solve('CP-SAT',c);b=solve('Brute Force',c)
    assert r.status=='OPTIMAL' and r.objective==b.objective and r.upper_bound==b.objective

def test_validation():
    with pytest.raises(ValueError):SolverConfig(0,3)
    with pytest.raises(ValueError):SolverConfig(2,2)
    with pytest.raises(ValueError):SolverConfig(2,3,-1)

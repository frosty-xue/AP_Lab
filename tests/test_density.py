import pytest
from aplab.density.engine import density_increment
from aplab.density.budget import DensityConfig
from aplab.generators.ternary import ternary_set
from aplab.analysis.bounds import illustrative_bound
from aplab.services.experiment_service import set_experiment

@pytest.mark.parametrize('mode',['E1','E2','E3','E4'])
def test_invariants(mode):
    a=set(ternary_set(81)); c=DensityConfig(mode=mode,evaluation_budget=120); r=density_increment(range(1,82),a,c)
    assert r['evaluations']<=c.evaluation_budget
    assert len(r['history'])<=c.max_rounds+1
    for prev,cur in zip(r['history'],r['history'][1:]):
        assert set(cur['region'])<set(prev['region']);assert cur['density']>prev['density']
        assert cur['count']==len(a&set(cur['region']))
        assert cur['size']/prev['size']>=c.min_retention and cur['size']>=c.min_size
        assert cur['loss']<=c.max_loss and cur['score']>0

def test_no_gain():
    assert density_increment(range(1,10),[])['stop_reason']=='NO_POSITIVE_CANDIDATE'
    assert density_increment(range(1,10),range(1,10))['stop_reason']=='FULL_DENSITY'

def test_budget():
    r=density_increment(range(1,82),ternary_set(81),DensityConfig(evaluation_budget=1));assert r['evaluations']<=1

def test_bound():
    assert illustrative_bound(10)>illustrative_bound(100)>0

def test_prefix_sums():
    rows=set_experiment([10,27,81])
    for kind in {r['kind'] for r in rows}:
        v=[r['reciprocal_sum'] for r in rows if r['kind']==kind];assert v==sorted(v)

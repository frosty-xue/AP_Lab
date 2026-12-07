import itertools
import random
import pytest
from aplab.domain.progression import find_progressions,progressions,is_ap_free
from aplab.generators.ternary import ternary_set
from aplab.generators.random_set import bernoulli_prefix,random_set

@pytest.mark.parametrize('n,k',[(1,3),(5,3),(10,4),(7,8),(20,5)])
def test_enumeration(n,k):
    oracle={a for a in itertools.combinations(range(1,n+1),k) if len({y-x for x,y in zip(a,a[1:])})==1}
    assert set(progressions(n,k))==oracle
    assert set(find_progressions(range(1,n+1),k))==oracle

def test_detector_metamorphic():
    rng=random.Random(42)
    for k in (3,4,5):
        for _ in range(20):
            a=rng.sample(range(-10,30),12)
            old=find_progressions(a,k); new=find_progressions([3*x+7 for x in a],k)
            assert set(new)=={tuple(3*x+7 for x in p) for p in old}

def test_edge_cases():
    assert is_ap_free([],3)
    assert find_progressions([3,1,2,1],3)==[(1,2,3)]
    with pytest.raises(ValueError):find_progressions([1],2)

@pytest.mark.parametrize('m',range(1,8))
def test_ternary(m):
    n=3**m;a=ternary_set(n);assert len(a)==2**m and is_ap_free(a,3)
    assert set(ternary_set(n-1))=={x for x in a if x<n}

def test_random():
    assert random_set(100,.4,3)==random_set(100,.4,3)
    assert bernoulli_prefix(40,.4,3)==tuple(x for x in bernoulli_prefix(100,.4,3) if x<=40)

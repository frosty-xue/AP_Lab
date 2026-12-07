"""Arithmetic progressions, with positive common difference only."""
from functools import lru_cache


def validate(n, k):
    if not isinstance(n, int) or n < 1 or not isinstance(k, int) or k < 3:
        raise ValueError('N 必须为正整数，k 必须为不小于 3 的整数')


def find_progressions(values, k=3, first_only=False):
    if k < 3: raise ValueError('k >= 3 required')
    a = sorted(set(values)); members = set(a); result = []
    if len(a) < k: return result
    for i, x in enumerate(a):
        for y in a[i+1:]:
            d = y-x
            if x+(k-1)*d > a[-1]: break
            if all(x+j*d in members for j in range(2,k)):
                result.append(tuple(x+j*d for j in range(k)))
                if first_only: return result
    return result


def is_ap_free(values,k=3):
    return not find_progressions(values,k,True)


@lru_cache(maxsize=8)
def progressions(n,k):
    validate(n,k)
    return tuple(tuple(a+j*d for j in range(k)) for d in range(1,(n-1)//(k-1)+1) for a in range(1,n-(k-1)*d+1))


def masks_by_vertex(n,k):
    """Index hyperedges by vertex for constant-time bitmask inclusion tests."""
    index=[[] for _ in range(n+1)]
    for ap in progressions(n,k):
        mask=sum(1<<(a-1) for a in ap)
        for a in ap: index[a].append(mask)
    return index

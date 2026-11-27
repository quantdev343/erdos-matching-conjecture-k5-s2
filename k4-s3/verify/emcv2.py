"""Independent verifier, general (k, s): no s+1 pairwise disjoint k-sets. m = k(s+1).
Written from scratch (adapted from the k=5 verifier, ../../verify/emcv.py). Sets are sorted tuples."""
from itertools import combinations
from math import comb


def trace_map(A, k, s):
    m = k * (s + 1)
    return tuple(min(a, m - k + i) for i, a in enumerate(A, start=1))


def nsat(B, k, s):
    m = k * (s + 1)
    sat = [b == m - k + i for i, b in enumerate(B, start=1)]
    assert sat == sorted(sat)  # saturated coords form a suffix
    return sum(sat)


def weight(B, n, k, s):
    """fibre size of trace_map over C([n],k): C(n-m+t, t)."""
    m = k * (s + 1)
    return comb(n - m + nsat(B, k, s), nsat(B, k, s))


def star_value(n, k, s):
    return comb(n, k) - comb(n - s, k)


def emc_value(n, k, s):
    return max(comb(k * (s + 1) - 1, k), star_value(n, k, s))


def universe(k, s):
    return list(combinations(range(1, k * (s + 1) + 1), k))


def elementary_shifts(B):
    S = set(B)
    out = []
    for b in B:
        if b - 1 >= 1 and (b - 1) not in S:
            out.append(tuple(sorted(S - {b} | {b - 1})))
    return out


def partitions(k, s):
    """All unordered (s+1)-block partitions of [m] into k-sets; canonical: each block
    contains the smallest element not in earlier blocks. Generator of tuples of blocks."""
    m = k * (s + 1)

    def rec(rest, acc):
        if not rest:
            yield tuple(acc)
            return
        a = rest[0]
        for r in combinations(rest[1:], k - 1):
            B = (a,) + r
            rs = set(r)
            nxt = [x for x in rest[1:] if x not in rs]
            acc.append(B)
            yield from rec(nxt, acc)
            acc.pop()

    yield from rec(list(range(1, m + 1)), [])

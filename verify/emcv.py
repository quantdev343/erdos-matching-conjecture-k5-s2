"""Independent verifier for EMC reduction (s=2, i.e. no 3 pairwise disjoint k-sets).

Written from scratch; does not use the claimant's code.
Ground set of the trace: [3k] = {1..3k}. Sets represented as sorted tuples.
"""
from itertools import combinations
from math import comb


def trace_map(A, k):
    """B*(A) = (min(a_i, 2k+i))_i, i 1-based."""
    return tuple(min(a, 2 * k + i) for i, a in enumerate(A, start=1))


def weight(B, n, k):
    """# of k-subsets A of [n] with B*(A)=B.
    t = number of saturated coordinates (b_i = 2k+i); they form a suffix.
    The saturated coords of A are any t-subset of {3k-t+1..n} -> C(n-3k+t, t)."""
    t = sum(1 for i, b in enumerate(B, start=1) if b == 2 * k + i)
    # sanity: saturated coordinates form a suffix
    sat = [b == 2 * k + i for i, b in enumerate(B, start=1)]
    assert sat == sorted(sat)
    return comb(n - 3 * k + t, t)


def bound(n, k):
    return comb(n, k) - comb(n - 2, k)


def emc_value(n, k):
    return max(comb(3 * k - 1, k), bound(n, k))


def universe(k):
    return list(combinations(range(1, 3 * k + 1), k))


def elementary_shifts(B):
    """All B' obtained by replacing one element b by b-1 (b-1 not in B, b-1>=1)."""
    S = set(B)
    out = []
    for b in B:
        if b - 1 >= 1 and (b - 1) not in S:
            out.append(tuple(sorted(S - {b} | {b - 1})))
    return out


def partition_triples(k):
    """All unordered triples {B1,B2,B3} partitioning [3k]. B1 contains 1, B2 contains min of rest."""
    m = 3 * k
    full = set(range(1, m + 1))
    res = []
    for r1 in combinations(range(2, m + 1), k - 1):
        B1 = (1,) + r1
        rest = sorted(full - set(B1))
        a = rest[0]
        for r2 in combinations(rest[1:], k - 1):
            B2 = (a,) + r2
            B3 = tuple(sorted(set(rest) - set(B2)))
            res.append((B1, B2, B3))
    return res

"""Reduced model for (k,s): shifted G in C([m],k), no (s+1) blocks partitioning [m],
sum_{B in G} w_n(B) >= K.  Base CNF cached per (k,s)."""
from cnfbase import CNF
from pbenc2 import assert_geq2
from emcv2 import universe, elementary_shifts, partitions, weight

_base = {}

def build_base(k, s):
    if (k, s) in _base:
        return _base[(k, s)]
    U = universe(k, s)
    idx = {B: i + 1 for i, B in enumerate(U)}
    shift_cl = [[-idx[B], idx[Bp]] for B in U for Bp in elementary_shifts(B)]
    part_cl = [[-idx[B] for B in P] for P in partitions(k, s)]
    _base[(k, s)] = (U, idx, shift_cl, part_cl)
    return _base[(k, s)]

def build(k, s, n, K):
    U, idx, shift_cl, part_cl = build_base(k, s)
    cnf = CNF(len(U))
    cnf.clauses = [list(c) for c in shift_cl] + [list(c) for c in part_cl]
    assert_geq2(cnf, [(idx[B], weight(B, n, k, s)) for B in U], K)
    return U, idx, cnf, dict(shift=len(shift_cl), parts=len(part_cl))

def check_family(G, k, s, n):
    """Independent check of a decoded family: down-set, no partition, weight (exact cover search)."""
    G = set(G)
    for B in G:
        for Bp in elementary_shifts(B):
            assert Bp in G, ("not shifted", B, Bp)
    m = k * (s + 1)
    bymin = {}
    for B in G:
        bymin.setdefault(B[0], []).append(frozenset(B))
    def rec(used, cnt):
        if cnt == s + 1:
            return True
        a = min(x for x in range(1, m + 1) if x not in used)
        for B in bymin.get(a, []):
            if not (B & used) and rec(used | B, cnt + 1):
                return True
        return False
    assert not rec(frozenset(), 0), "partition found"
    return sum(weight(B, n, k, s) for B in G)

"""Build the reduced model for given k, n, threshold K: is there a shifted G in C([3k],k)
with no partition triple of [3k] and sum_{B in G} w_n(B) >= K ?"""
from emcv import universe, elementary_shifts, partition_triples, weight
from pbenc import CNF, weighted_sum_bits, assert_geq
from pbenc2 import assert_geq2


def build_base(k):
    U = universe(k)
    idx = {B: i + 1 for i, B in enumerate(U)}
    cnf = CNF(len(U))
    nshift = 0
    for B in U:
        for Bp in elementary_shifts(B):
            cnf.add([-idx[B], idx[Bp]])  # x_B -> x_{B'}
            nshift += 1
    tr = partition_triples(k)
    for (a, b, c) in tr:
        cnf.add([-idx[a], -idx[b], -idx[c]])
    return U, idx, cnf, nshift, len(tr)


def build(k, n, K, enc=1):
    U, idx, cnf, nshift, ntr = build_base(k)
    terms = [(idx[B], weight(B, n, k)) for B in U]
    if enc == 1:
        bits = weighted_sum_bits(cnf, terms)
        assert_geq(cnf, bits, K)
    else:
        assert_geq2(cnf, terms, K)
    return U, idx, cnf, dict(shift=nshift, triples=ntr)


def check_family(G, k, n):
    """Independent re-check of a decoded family: down-set, no partition triple, weight."""
    G = set(G)
    for B in G:
        for Bp in elementary_shifts(B):
            assert Bp in G, ("not shifted", B, Bp)
    full = frozenset(range(1, 3 * k + 1))
    Gl = [frozenset(B) for B in G]
    Gs = set(Gl)
    for i in range(len(Gl)):
        for j in range(i + 1, len(Gl)):
            if not (Gl[i] & Gl[j]) and (full - Gl[i] - Gl[j]) in Gs:
                raise AssertionError("partition triple")
    return sum(weight(B, n, k) for B in G)

"""Validation of the CNF encoding.
(1) Semantic test: for random down-sets G (any assignment of x), set every GTE node var to its
    intended meaning and check that every non-root clause is satisfied.
(2) Threshold test: for k=3,4 (and k=5 at n=15,16) the CNF with target T is UNSAT at T = opt
    and SAT at T = opt-1, where opt comes from RC2; SAT models are decoded and the family is
    re-checked by brute force (weight sum, down-set, no 3-partition)."""
import random, sys
from pysat.solvers import Solver
import make_cnf
from emc_model import build, weights

# --- instrumented copy of merge to record node semantics ---
records = []
orig_merge = make_cnf.merge
def rec_merge(enc, L, R, cap):
    out = orig_merge(enc, L, R, cap)
    records.append((L, R, out))
    return out
make_cnf.merge = rec_merge


def semantic_test(k, n, trials=30):
    records.clear()
    enc, T, nbase = make_cnf.make(k, n)
    sets, idx, impl, parts = build(k)
    w = weights(sets, k, n)
    N = len(sets)
    for _ in range(trials):
        p = random.random()
        x = {i + 1: (random.random() < p) for i in range(N)}
        val = dict(x)
        sums = {}
        # leaf nodes: value var -> sum
        def node_sum(node):
            vals, M = node
            key = id(M)
            if key in sums:
                return sums[key]
            raise KeyError
        # evaluate bottom-up: records are in creation order (children before parent)
        leafsum = {}
        for L, R, O in records:
            for ch in (L, R):
                if id(ch[1]) not in sums:
                    # must be a leaf
                    (v0,) = ch[1].values()
                    assert len(ch[1]) == 1
                    wt = ch[0][0]
                    sums[id(ch[1])] = wt if x[v0] else 0
            s = min(sums[id(L[1])] + sums[id(R[1])], T + 1)
            sums[id(O[1])] = s
            for v, var in O[1].items():
                val[var] = (s >= v)
        # direct sum check at root
        root = records[-1][2]
        true_sum = min(sum(w[i] for i in range(N) if x[i + 1]), T + 1)
        assert sums[id(root[1])] == true_sum
        for cl in enc.clauses[nbase:-1]:
            assert any((val[abs(l)] if l > 0 else not val[abs(l)]) for l in cl), cl
    return True


def check_family(k, n, G):
    from itertools import combinations
    Gs = set(G)
    m = 3 * k
    w = dict(zip(*[build(k)[0], weights(build(k)[0], k, n)]))
    # down-set
    for A in G:
        for i in range(k):
            lo = A[i - 1] if i else 0
            if A[i] - 1 > lo:
                assert A[:i] + (A[i] - 1,) + A[i + 1:] in Gs
    # no 3 disjoint (direct)
    L = list(G)
    for a, b in combinations(L, 2):
        if set(a) & set(b):
            continue
        c = tuple(sorted(set(range(1, m + 1)) - set(a) - set(b)))
        if c in Gs:
            return None
    return sum(w[B] for B in G)


def threshold_test(k, n, opt):
    sets = build(k)[0]
    for T, expect in ((opt, False), (opt - 1, True)):
        enc, _, _ = make_cnf.make(k, n, target=T)
        with Solver(name='cd19', bootstrap_with=enc.clauses) as s:
            r = s.solve()
            assert r == expect, (k, n, T, r)
            if r:
                mdl = s.get_model()
                G = [sets[v - 1] for v in mdl[:len(sets)] if v > 0]
                tot = check_family(k, n, G)
                assert tot is not None and tot >= T + 1, (tot, T)
    return True


if __name__ == "__main__":
    random.seed(1)
    for k, n in [(3, 9), (3, 12), (4, 13), (4, 17), (5, 16), (5, 22)]:
        semantic_test(k, n, trials=10 if k == 5 else 40)
        print("semantic ok", k, n, flush=True)
    from emc_model import conj_bound
    for k, ns in [(3, range(9, 16)), (4, range(12, 20)), (5, [15, 16])]:
        for n in ns:
            threshold_test(k, n, conj_bound(k, n))
            print("threshold ok", k, n, flush=True)

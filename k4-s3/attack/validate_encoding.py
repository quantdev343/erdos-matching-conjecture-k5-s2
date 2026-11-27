"""Validation of the general-(k,s) CNF encoding.
(1) Semantic test: random assignments of the x_B (arbitrary, not only down-sets); every GTE node
    var set to its intended meaning "sum below >= v"; every non-root clause must be satisfied.
(2) Threshold test at known values T0 = m(n,k,s): CNF(target=T0) UNSAT and CNF(target=T0-1) SAT.
    The SAT model is decoded to G and re-checked by brute force: down-set, contains no
    (s+1)-partition of [m] (checked against an independent enumeration), weight >= T0.
    Then the lifted family F = {A in C([n],k): B*(A) in G} is built in [n] and checked
    WITHOUT the reduction: |F| >= T0, and F has no s+1 pairwise disjoint members, decided by an
    independent SAT query (choose s+1 members of F, at most one through each point of [n]).
Usage: python validate_encoding.py [quick]"""
import random, sys, time
from itertools import combinations
from math import comb
from pysat.solvers import Solver
from pysat.card import CardEnc, EncType
import make_cnf
from emc_model import build, weights, conj_bound

records = []
orig_merge = make_cnf.merge
def rec_merge(enc, L, R, cap):
    out = orig_merge(enc, L, R, cap)
    records.append((L, R, out))
    return out
make_cnf.merge = rec_merge


def semantic_test(k, s, n, trials=20):
    records.clear()
    enc, T, nbase = make_cnf.make(k, s, n)
    sets = make_cnf._cache[(k, s)][0]
    w = weights(sets, k, s, n)
    N = len(sets)
    for _ in range(trials):
        p = random.random()
        x = {i + 1: (random.random() < p) for i in range(N)}
        val = dict(x)
        sums = {}
        for L, R, O in records:
            for ch in (L, R):
                if id(ch[1]) not in sums:
                    assert len(ch[1]) == 1
                    (v0,) = ch[1].values()
                    sums[id(ch[1])] = ch[0][0] if x[v0] else 0
            sm = min(sums[id(L[1])] + sums[id(R[1])], T + 1)
            sums[id(O[1])] = sm
            for v, var in O[1].items():
                val[var] = (sm >= v)
        root = records[-1][2]
        assert sums[id(root[1])] == min(sum(w[i] for i in range(N) if x[i + 1]), T + 1)
        for cl in enc.clauses[nbase:-1]:
            assert any((val[abs(l)] if l > 0 else not val[abs(l)]) for l in cl), cl
    return True


def has_partition_indep(G, k, s):
    """independent search: does G contain s+1 sets partitioning [m]?"""
    m = k * (s + 1)
    Gs = sorted(G)
    by_min = {}
    for B in Gs:
        by_min.setdefault(B[0], []).append(set(B))
    Gset = set(map(tuple, Gs))
    def rec(used):
        if len(used) == m:
            return True
        rest = sorted(set(range(1, m + 1)) - used)
        r = rest[0]
        if len(rest) == k:
            return tuple(rest) in Gset
        cands = by_min.get(r, [])
        if len(cands) <= comb(len(rest) - 1, k - 1):
            it = (B for B in cands if not (B & used))
        else:   # enumerate the blocks containing r inside rest instead
            it = (set((r,) + bt) for bt in combinations(rest[1:], k - 1) if (r,) + bt in Gset)
        for B in it:
            if rec(used | B):
                return True
        return False
    return rec(set())


def matching_sat(F, n, t):
    """True iff F (list of sets in [n]) has t pairwise disjoint members (SAT query)."""
    N = len(F)
    if F and len(set().union(*map(set, F))) < t * len(F[0]):
        return False   # t disjoint k-sets need t*k points (avoids a pigeonhole-hard SAT call)
    Tr = set(range(1, t))
    if all(Tr & set(A) for A in F):
        return False   # every member meets a (t-1)-set: t disjoint members would need t distinct points of it
    cls = []
    top = N
    for p in range(1, n + 1):
        lits = [i + 1 for i, A in enumerate(F) if p in A]
        if len(lits) > 1:
            e = CardEnc.atmost(lits, 1, top_id=top, encoding=EncType.seqcounter)
            top = max(top, e.nv)
            cls += e.clauses
    e = CardEnc.atleast(list(range(1, N + 1)), t, top_id=top, encoding=EncType.seqcounter)
    cls += e.clauses
    with Solver(name="cd19", bootstrap_with=cls) as S:
        r = S.solve()
        if r:
            mdl = set(l for l in S.get_model() if 0 < l <= N)
            chosen = [F[i - 1] for i in mdl]
            assert len(chosen) >= t
            for a, b in combinations(chosen, 2):
                assert not (set(a) & set(b))
        return r


def check_family(k, s, n, G, T0):
    m = k * (s + 1)
    sets = make_cnf._cache[(k, s)][0]
    w = dict(zip(sets, weights(sets, k, s, n)))
    Gs = set(G)
    for A in G:
        for i in range(k):
            lo = A[i - 1] if i else 0
            if A[i] - 1 > lo:
                assert A[:i] + (A[i] - 1,) + A[i + 1:] in Gs
    assert not has_partition_indep(G, k, s)
    tot = sum(w[B] for B in G)
    assert tot >= T0, (tot, T0)
    F = [A for A in combinations(range(1, n + 1), k)
         if tuple(min(a, m - k + i + 1) for i, a in enumerate(A)) in Gs]
    assert len(F) == tot
    assert not matching_sat(F, n, s + 1)
    return tot


def threshold_test(k, s, n, T0):
    sets = build(k, s, with_parts=False)[0]
    out = []
    for T, expect in ((T0, False), (T0 - 1, True)):
        enc, _, _ = make_cnf.make(k, s, n, target=T)
        t = time.time()
        with Solver(name='cd19', bootstrap_with=enc.clauses) as S:
            r = S.solve()
            assert r == expect, (k, s, n, T, r)
            if r:
                mdl = S.get_model()
                G = [sets[v - 1] for v in mdl[:len(sets)] if v > 0]
                tot = check_family(k, s, n, G, T0)
                out.append(f"SAT@{T + 1} (family weight {tot}, |G|={len(G)}, lifted family "
                           f"matching-free by direct SAT check)")
            else:
                out.append(f"UNSAT@{T + 1}")
        out[-1] += f" {time.time() - t:.1f}s"
    return out


if __name__ == "__main__":
    random.seed(1)
    quick = len(sys.argv) > 1
    # sanity test of the independent matching checker
    assert matching_sat([(1, 2), (3, 4), (5, 6)], 6, 3) and not matching_sat([(1, 2), (2, 3), (1, 3)], 3, 2)
    for k, s, n in [(2, 3, 10), (3, 3, 14), (3, 2, 11), (4, 3, 17), (4, 3, 24)]:
        semantic_test(k, s, n, trials=5 if k == 4 else 30)
        print("semantic ok", k, s, n, flush=True)
    # known values: k=2 (Erdos-Gallai 1959), k=3 (Frankl 2017, all n), k=4,s=2 (prior cert + Frankl
    # 2013 for n>=18), Kleitman n = k(s+1), Frankl 2013 n >= (2s+1)k - s.
    cases = [(2, 3, range(8, 16)), (2, 4, range(10, 18)), (3, 3, range(12, 21)),
             (3, 4, range(15, 22)), (4, 2, range(12, 20)), (4, 3, [16, 25, 26])]
    if quick:
        cases = [(4, 3, [16, 25])]
    for k, s, ns in cases:
        for n in ns:
            r = threshold_test(k, s, n, conj_bound(k, n, s))
            print(f"threshold ok k={k} s={s} n={n} T0={conj_bound(k, n, s)}: " + "; ".join(r), flush=True)

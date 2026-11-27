"""Independent cross-check WITHOUT the partition lemma / projection: one variable per k-subset of
[n], shift implications (WLOG shifted, the only lemma used), a clause forbidding EVERY (s+1)-tuple
of pairwise disjoint k-sets of [n], and an unweighted cardinality constraint |F| >= t.
Decision version: t = T0+1 must be UNSAT and t = T0 SAT (decoded family re-checked).
Usage: python direct_check.py k s n [n ...]"""
import sys, time
from itertools import combinations
from pysat.solvers import Solver
from pysat.card import CardEnc, EncType
from emc_model import conj_bound, partitions


def run(k, s, n, t, check_model=True):
    m = k * (s + 1)
    sets = list(combinations(range(1, n + 1), k))
    idx = {B: i + 1 for i, B in enumerate(sets)}
    N = len(sets)
    S = Solver(name="cd19")
    for A in sets:
        for i in range(k):
            lo = A[i - 1] if i else 0
            if A[i] - 1 > lo:
                S.add_clause([-idx[A], idx[A[:i] + (A[i] - 1,) + A[i + 1:]]])
    # partitions of [m] as positional patterns; map through each m-subset U of [n]
    pats = list(partitions(m, k))
    cnt = 0
    for U in combinations(range(1, n + 1), m):
        loc = {}
        for P in pats:
            cl = []
            for blk in P:
                v = loc.get(blk)
                if v is None:
                    v = loc[blk] = idx[tuple(U[b - 1] for b in blk)]
                cl.append(-v)
            S.add_clause(cl)
            cnt += 1
    e = CardEnc.atleast(list(range(1, N + 1)), t, top_id=N, encoding=EncType.seqcounter)
    for cl in e.clauses:
        S.add_clause(cl)
    t0 = time.time()
    r = S.solve()
    ts = time.time() - t0
    if r and check_model:
        F = [sets[v - 1] for v in S.get_model()[:N] if v > 0]
        assert len(F) >= t
        Fs = set(F)
        from validate_encoding import matching_sat
        assert not matching_sat(F, n, s + 1)
    S.delete()
    return r, cnt, ts


if __name__ == "__main__":
    k, s = int(sys.argv[1]), int(sys.argv[2])
    for n in map(int, sys.argv[3:]):
        T0 = conj_bound(k, n, s)
        t = time.time()
        r1, cnt, ts1 = run(k, s, n, T0 + 1)
        r0, _, ts0 = run(k, s, n, T0)
        ok = (r1 is False) and (r0 is True)
        print(f"DIRECT k={k} s={s} n={n} disjoint_tuples={cnt} T0={T0}: |F|>={T0+1} "
              f"{'SAT' if r1 else 'UNSAT'} ({ts1:.1f}s), |F|>={T0} {'SAT' if r0 else 'UNSAT'} "
              f"({ts0:.1f}s) -> optimum {'= T0' if ok else 'MISMATCH'}; total {time.time()-t:.0f}s",
              flush=True)

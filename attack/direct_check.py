"""Independent cross-check of the trace reduction: optimise directly over shifted families of
k-subsets of [n] (one variable per k-set, shift implications, a clause for EVERY triple of
pairwise disjoint k-sets of [n]).  Uses only 'WLOG shifted'.  RC2 optimum, k,n small."""
import sys, time
from itertools import combinations
from pysat.formula import WCNF
from pysat.examples.rc2 import RC2
from emc_model import conj_bound

k = int(sys.argv[1])
for n in map(int, sys.argv[2:]):
    sets = list(combinations(range(1, n + 1), k))
    idx = {B: i + 1 for i, B in enumerate(sets)}
    wc = WCNF()
    for A in sets:
        for i in range(k):
            lo = A[i - 1] if i else 0
            if A[i] - 1 > lo:
                wc.append([-idx[A], idx[A[:i] + (A[i] - 1,) + A[i + 1:]]])
    cnt = 0
    for U in combinations(range(1, n + 1), 3 * k):
        U0 = U[0]
        rest0 = U[1:]
        for At in combinations(rest0, k - 1):
            A = (U0,) + At
            rest = [u for u in rest0 if u not in At]
            r0 = rest[0]
            for Bt in combinations(rest[1:], k - 1):
                B = (r0,) + Bt
                C = tuple(u for u in rest if u != r0 and u not in Bt)
                wc.append([-idx[A], -idx[B], -idx[C]])
                cnt += 1
    for i in range(len(sets)):
        wc.append([i + 1], weight=1)
    t = time.time()
    with RC2(wc, solver='g4', adapt=True, exhaust=True, minz=True) as rc:
        rc.compute()
        opt = len(sets) - rc.cost
    print(f"DIRECT k={k} n={n} triples={cnt} opt={opt} conj={conj_bound(k, n)} t={time.time()-t:.1f}s", flush=True)

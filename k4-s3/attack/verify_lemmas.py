"""Brute-force checks of the general-(k,s) reduction lemmas.
(W) weight formula: for every A in C([n],k), B*(A)_i = min(a_i, m-k+i) is a k-subset of [m],
    B*(A) <= A, B*(A) is the largest k-subset of [m] below A, and #{A : B*(A)=B} = w_n(B).
(E) exhaustive over ALL shifted families F of C([n],k) for tiny (k,s,n):
    (1) F has s+1 pairwise disjoint members  <=>  F has s+1 members partitioning [m];
    (2) A in F  =>  B*(A) in G := F cap C([m],k);  so |F| <= sum_{B in G} w_n(B);
    (3) F_max(G) = {A : B*(A) in G} is shifted, has trace G, and has a (s+1)-matching iff G
        contains an (s+1)-partition of [m]; |F_max(G)| = sum_G w_n.
    and the max of sum_G w_n over partition-free down-sets G equals the max |F| (= EMC value).
"""
import sys
from itertools import combinations
from collections import Counter
from math import comb
from emc_model import build, weights, conj_bound, partitions


def bstar(A, k, m):
    return tuple(min(a, m - k + i + 1) for i, a in enumerate(A))


def leq(B, A):
    return all(b <= a for a, b in zip(A, B))


def check_weights(k, s, ns):
    m = k * (s + 1)
    sets = list(combinations(range(1, m + 1), k))
    for n in ns:
        cnt = Counter()
        for A in combinations(range(1, n + 1), k):
            B = bstar(A, k, m)
            assert all(B[i] < B[i + 1] for i in range(k - 1)) and B[-1] <= m and B[0] >= 1
            assert leq(B, A)
            cnt[B] += 1
        if n <= m + 3 and comb(n, k) * len(sets) <= 3_000_000:   # maximality, brute force
            for A in combinations(range(1, n + 1), k):
                B = bstar(A, k, m)
                for C in sets:
                    if leq(C, A):
                        assert leq(C, B)
        w = weights(sets, k, s, n)
        assert all(cnt[B] == wi for B, wi in zip(sets, w)), (k, s, n)
    print(f"weights ok k={k} s={s} n={min(ns)}..{max(ns)}", flush=True)


def downsets(elems, lower):
    """all down-sets; elems in a linear extension order; lower[e] = lower covers."""
    N = len(elems)
    cur = set()
    def rec(i):
        if i == N:
            yield frozenset(cur)
            return
        e = elems[i]
        yield from rec(i + 1)
        if all(l in cur for l in lower[e]):
            cur.add(e)
            yield from rec(i + 1)
            cur.discard(e)
    yield from rec(0)


def has_matching(F, k, t):
    """F (iterable of k-tuples) contains t pairwise disjoint members."""
    L = sorted(F)
    def rec(start, used, t):
        if t == 0:
            return True
        for i in range(start, len(L)):
            if not (used & set(L[i])):
                if rec(i + 1, used | set(L[i]), t - 1):
                    return True
        return False
    return rec(0, frozenset(), t)


def exhaustive(k, s, n):
    m = k * (s + 1)
    allsets = sorted(combinations(range(1, n + 1), k), key=lambda A: (sum(A), A))
    lower = {}
    for A in allsets:
        lw = []
        for i in range(k):
            lo = A[i - 1] if i else 0
            if A[i] - 1 > lo:
                lw.append(A[:i] + (A[i] - 1,) + A[i + 1:])
        lower[A] = lw
    msets = list(combinations(range(1, m + 1), k))
    w = dict(zip(msets, weights(msets, k, s, n)))
    parts = [set(P) for P in partitions(m, k)]
    best_F = 0
    cnt = 0
    for F in downsets(allsets, lower):
        cnt += 1
        G = frozenset(B for B in F if B[-1] <= m)
        hasP = any(all(b in G for b in P) for P in parts)
        hasM = has_matching(F, k, s + 1)
        assert hasM == hasP, (F,)
        for A in F:
            assert bstar(A, k, m) in G
        tot = sum(w[B] for B in G)
        assert len(F) <= tot
        Fmax = frozenset(A for A in allsets if bstar(A, k, m) in G)
        assert F <= Fmax and len(Fmax) == tot
        assert all(all(l in Fmax for l in lower[A]) for A in Fmax)
        assert frozenset(B for B in Fmax if B[-1] <= m) == G
        assert has_matching(Fmax, k, s + 1) == hasP
        if not hasM:
            best_F = max(best_F, len(F))
    assert best_F == conj_bound(k, n, s), (best_F, conj_bound(k, n, s))
    print(f"exhaustive ok k={k} s={s} n={n}: {cnt} shifted families, max={best_F} "
          f"(EMC value {conj_bound(k, n, s)})", flush=True)


if __name__ == "__main__":
    for k, s, ns in [(2, 2, range(6, 16)), (2, 3, range(8, 18)), (2, 4, range(10, 20)),
                     (3, 2, range(9, 20)), (3, 3, range(12, 22)), (3, 4, range(15, 24)),
                     (4, 2, range(12, 22)), (4, 3, range(16, 27)), (5, 2, range(15, 25)),
                     (6, 2, range(18, 29))]:
        check_weights(k, s, ns)
    for k, s, n in [(2, 2, 6), (2, 2, 7), (2, 2, 8), (2, 2, 9), (2, 3, 8), (2, 3, 9), (2, 3, 10),
                    (2, 3, 11), (2, 4, 10), (2, 4, 11), (3, 2, 9), (3, 2, 10)]:
        exhaustive(k, s, n)

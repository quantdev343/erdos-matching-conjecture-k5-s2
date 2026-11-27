"""Reduced model for the Erdos Matching Conjecture, general (k, s): no s+1 pairwise disjoint k-sets.

m = k(s+1).  Reduction (proofs in RESULT.md):
 * WLOG F is shifted (= a down-set in the componentwise order on sorted k-tuples).
 * Partition lemma: a shifted F has s+1 pairwise disjoint members iff it has s+1 members
   partitioning [m].
 * Projection: B*(A) = (min(a_i, m-k+i))_i is the componentwise-largest k-subset of [m] below A.
   max |F| = max over down-sets G of C([m],k) containing no (s+1)-partition of [m] of
   sum_{B in G} w_n(B),  w_n(B) = #{A in C([n],k) : B*(A) = B} = C(n - m + k - j, k - j),
   j = largest index with b_j < m-k+j (j = 0 if none).
"""
from itertools import combinations
from math import comb


def partitions(m, k):
    """All partitions of [1..m] into m/k blocks of size k; each yielded as a tuple of sorted
    k-tuples, blocks ordered by their minimum element."""
    def rec(rest):
        if not rest:
            yield ()
            return
        r0 = rest[0]
        for bt in combinations(rest[1:], k - 1):
            blk = (r0,) + bt
            sb = set(bt)
            rem = [x for x in rest[1:] if x not in sb]
            for tail in rec(rem):
                yield (blk,) + tail
    yield from rec(list(range(1, m + 1)))


def build(k, s, with_parts=True):
    m = k * (s + 1)
    sets = list(combinations(range(1, m + 1), k))
    idx = {B: i + 1 for i, B in enumerate(sets)}  # SAT var ids 1..N
    impl = []  # (a, b): x_a -> x_b, covering steps a_i -> a_i - 1 of the componentwise order
    for A in sets:
        for i in range(k):
            lo = A[i - 1] if i > 0 else 0
            if A[i] - 1 > lo:
                B = A[:i] + (A[i] - 1,) + A[i + 1:]
                impl.append((idx[A], idx[B]))
    parts = None
    if with_parts:
        parts = [tuple(idx[b] for b in P) for P in partitions(m, k)]
    return sets, idx, impl, parts


def tail_class(B, k, s):
    m = k * (s + 1)
    for i in range(k, 0, -1):
        if B[i - 1] < m - k + i:
            return i
    return 0


def weight(B, k, s, n):
    m = k * (s + 1)
    j = tail_class(B, k, s)
    return comb(n - (m - k + j), k - j)


def weights(sets, k, s, n):
    w = [weight(B, k, s, n) for B in sets]
    assert sum(w) == comb(n, k), (sum(w), comb(n, k))
    return w


def conj_bound(k, n, s):
    return max(comb(n, k) - comb(n - s, k), comb(k * (s + 1) - 1, k))


if __name__ == "__main__":
    from math import factorial
    for k, s in ((3, 2), (4, 2), (5, 2), (2, 3), (3, 3), (4, 3)):
        sets, idx, impl, parts = build(k, s)
        m = k * (s + 1)
        expect = factorial(m) // (factorial(k) ** (s + 1) * factorial(s + 1))
        assert len(parts) == expect == len(set(parts))
        print(k, s, len(sets), len(impl), len(parts))

"""Reduced model for the Erdos Matching Conjecture with s+1 = 3 (no 3 pairwise disjoint k-sets).

Reduction (see RESULT.md):
 * WLOG F is shifted.  A shifted F has 3 pairwise disjoint members iff it has 3 members
   partitioning [m], m = 3k (map the union U order-preservingly onto [m]; every element
   moves down, so each set moves down in the shifting order and stays in F).
 * Let G = F restricted to k-subsets of [m].  For A in C([n],k) let
   B*(A) = (min(a_i, m-k+i))_i  -- the largest B <= A (componentwise) with B within [m].
   Shiftedness gives A in F  =>  B*(A) in G.  Conversely F_max(G) = {A : B*(A) in G} is
   shifted, has the same trace G, and no 3 disjoint members.  So
      max |F| = max over shifted G (down-sets of C([m],k) in the componentwise order)
                with no 3-partition of [m] inside G of  sum_{B in G} w_n(B),
   w_n(B) = #{A : B*(A) = B}.
"""
from itertools import combinations
from math import comb


def build(k, n=None):
    m = 3 * k
    sets = list(combinations(range(1, m + 1), k))
    idx = {B: i + 1 for i, B in enumerate(sets)}  # SAT var ids 1..N
    # covering relations of the componentwise order: A -> A with a_i decreased by 1
    impl = []  # (a, b) meaning x_a -> x_b
    for A in sets:
        for i in range(k):
            lo = A[i - 1] if i > 0 else 0
            if A[i] - 1 > lo:
                B = A[:i] + (A[i] - 1,) + A[i + 1:]
                impl.append((idx[A], idx[B]))
    # 3-partitions of [m]
    parts = []
    full = frozenset(range(1, m + 1))
    for A in sets:
        if A[0] != 1:
            continue
        rest = sorted(full - set(A))
        r0 = rest[0]
        for Bt in combinations(rest[1:], k - 1):
            B = (r0,) + Bt
            C = tuple(sorted(set(rest) - set(B)))
            parts.append((idx[A], idx[B], idx[C]))
    return sets, idx, impl, parts


def weight(B, k, n):
    m = 3 * k
    j = 0
    for i in range(k, 0, -1):
        if B[i - 1] < m - k + i:
            j = i
            break
    return comb(n - (m - k + j), k - j)


def weights(sets, k, n):
    w = [weight(B, k, n) for B in sets]
    assert sum(w) == comb(n, k), (sum(w), comb(n, k))
    return w


def conj_bound(k, n, s=2):
    return max(comb(n, k) - comb(n - s, k), comb(k * (s + 1) - 1, k))


if __name__ == "__main__":
    for k in (3, 4, 5):
        sets, idx, impl, parts = build(k)
        print(k, len(sets), len(impl), len(parts))

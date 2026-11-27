"""Random test of the reduction lemmas for s = 3 with k >= 3 (exhaustive enumeration is out of
reach there): random shifted families F (down-closures of a few random k-sets of [n]); check
 (1) F has s+1 pairwise disjoint members (independent SAT query on F in [n]) <=> G = trace has
     an (s+1)-partition of [m];  (2) A in F => B*(A) in G;  (3) F_max(G) shifted, trace G,
     |F_max| = sum_G w_n, and F_max matching-free <=> G partition-free."""
import random, sys
from itertools import combinations
from emc_model import weights, partitions
from validate_encoding import matching_sat, has_partition_indep

def bstar(A, k, m): return tuple(min(a, m - k + i + 1) for i, a in enumerate(A))

def down_closure(gens, k):
    out, stack = set(), list(gens)
    while stack:
        A = stack.pop()
        if A in out: continue
        out.add(A)
        for i in range(k):
            lo = A[i - 1] if i else 0
            if A[i] - 1 > lo: stack.append(A[:i] + (A[i] - 1,) + A[i + 1:])
    return out

random.seed(11)
for k, s, n, trials in [(3, 3, 13, 300), (3, 3, 15, 300), (4, 3, 17, 150), (4, 3, 20, 100), (3, 4, 16, 150)]:
    m = k * (s + 1)
    allsets = list(combinations(range(1, n + 1), k))
    msets = list(combinations(range(1, m + 1), k))
    w = dict(zip(msets, weights(msets, k, s, n)))
    cnt = [0, 0]
    for _ in range(trials):
        gens = random.sample(allsets, random.randint(1, 6))
        F = down_closure(gens, k)
        G = {B for B in F if B[-1] <= m}
        hasP = has_partition_indep(G, k, s)
        hasM = matching_sat(sorted(F), n, s + 1)
        assert hasM == hasP
        assert all(bstar(A, k, m) in G for A in F)
        Fmax = {A for A in allsets if bstar(A, k, m) in G}
        assert F <= Fmax and len(Fmax) == sum(w[B] for B in G)
        assert down_closure(Fmax, k) == Fmax and {B for B in Fmax if B[-1] <= m} == G
        assert matching_sat(sorted(Fmax), n, s + 1) == hasP
        cnt[hasP] += 1
    print(f"random lemma test ok k={k} s={s} n={n}: {trials} shifted families "
          f"({cnt[1]} with an (s+1)-matching, {cnt[0]} without)", flush=True)

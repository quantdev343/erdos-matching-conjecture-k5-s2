"""Brute-force / random checks of the general-(k,s) reduction, focus on s = 3."""
import random, sys
from itertools import combinations
from math import comb
from collections import Counter
from emcv2 import trace_map, weight, nsat, universe, elementary_shifts, partitions, star_value

random.seed(2026)
out = []
def log(*a):
    s = " ".join(map(str, a)); print(s, flush=True); out.append(s)

def leq(B, A): return all(b <= a for b, a in zip(B, A))

def has_matching(F, r):
    """exact: are there r pairwise disjoint members of F?"""
    F = [frozenset(A) for A in F]
    def rec(start, used, cnt):
        if cnt == r: return True
        for i in range(start, len(F)):
            if not (F[i] & used):
                if rec(i + 1, used | F[i], cnt + 1): return True
        return False
    return rec(0, frozenset(), 0)

def has_partition(F, k, s):
    Fs = set(F)
    return any(all(B in Fs for B in P) for P in partitions(k, s))

def down_closure(gens):
    seen = set(gens); st = list(gens)
    while st:
        B = st.pop()
        for C in elementary_shifts(B):
            if C not in seen: seen.add(C); st.append(C)
    return seen

def is_down(F, n, k):
    Fs = set(F)
    return all(C in Fs for B in Fs for C in elementary_shifts(B))

def shift(F, i, j):
    Fs = set(F); new = set()
    for A in Fs:
        if j in A and i not in A:
            Ap = tuple(sorted(set(A) - {j} | {i}))
            if Ap not in Fs: new.add(Ap); continue
        new.add(A)
    return new

# (0) componentwise order == reflexive-transitive closure of elementary shifts
for (n, k) in [(9, 3), (10, 4), (8, 2)]:
    U = list(combinations(range(1, n + 1), k))
    ok = all(down_closure([A]) == {B for B in U if leq(B, A)} for A in U)
    log(f"(a0) order == closure of elementary shifts on C([{n}],{k}): {ok}")
    assert ok

# (a) shifting lemma for s=3 (no 4 pairwise disjoint): random families
for (k, n, trials) in [(2, 9, 60), (2, 10, 40), (3, 12, 15)]:
    U = list(combinations(range(1, n + 1), k)); s = 3
    cnt = Counter()
    for _ in range(trials):
        p = random.uniform(0.15, 0.6)
        F = {A for A in U if random.random() < p}
        nu4 = has_matching(F, 4)
        G = set(F)
        changed = True
        while changed:
            changed = False
            for i in range(1, n + 1):
                for j in range(i + 1, n + 1):
                    H = shift(G, i, j)
                    assert len(H) == len(G)
                    if not nu4: assert not has_matching(H, 4), "shift created 4-matching"
                    if H != G: G = H; changed = True
        assert is_down(G, n, k)
        if not nu4: assert not has_matching(G, 4)
        cnt[nu4] += 1
    log(f"(a) shifting k={k} n={n}: {trials} random families (with/without 4-matching: {dict(cnt)}); size preserved, no 4-matching created, fixed point down-set: OK")

# (b) shifted F: 4 pairwise disjoint <=> 4 members partitioning [m]
for (k, n, trials) in [(2, 9, 300), (2, 11, 300), (3, 12, 120), (3, 13, 80), (3, 14, 60)]:
    s = 3; m = k * (s + 1)
    U = list(combinations(range(1, n + 1), k))
    cnt = Counter()
    for _ in range(trials):
        gens = random.sample(U, random.randint(1, 6))
        F = down_closure(gens)
        a, b = has_matching(F, 4), has_partition({B for B in F if B[-1] <= m}, k, s)
        assert a == b, (k, n, gens)
        cnt[a] += 1
    log(f"(b) partition lemma k={k} s=3 n={n}: {trials} random shifted families, agree in all (True/False counts {dict(cnt)})")

# (c) projection: fibre sizes, B* in C([m],k), B* <= A, maximal
for (k, s, nmax) in [(2, 3, 16), (3, 3, 19), (4, 3, 26), (4, 2, 20), (3, 2, 16), (5, 3, 23), (2, 4, 14)]:
    m = k * (s + 1)
    for n in range(m, nmax + 1):
        U = universe(k, s)
        fib = Counter()
        for A in combinations(range(1, n + 1), k):
            B = trace_map(A, k, s)
            assert all(B[i] < B[i + 1] for i in range(k - 1)) and B[-1] <= m and leq(B, A)
            fib[B] += 1
        assert set(fib) == set(U)
        bad = [B for B in U if fib[B] != weight(B, n, k, s)]
        assert not bad, (k, s, n, bad[:3])
        assert sum(weight(B, n, k, s) for B in U) == comb(n, k)
    log(f"(c) fibre formula C(n-m+t,t) exact for k={k} s={s} m={m} n={m}..{nmax} (all A enumerated)")
# maximality (every C in C([m],k) with C<=A has C<=B*(A)) for k=3,s=3,n=15
k, s, n = 3, 3, 15
U = universe(k, s)
for A in combinations(range(1, n + 1), k):
    B = trace_map(A, k, s)
    assert all(leq(C, B) for C in U if leq(C, A))
log("(c') B*(A) is the max element of C([m],k) below A (k=3,s=3,n=15): OK")
# (c'') on random shifted families B*(A) in F
for _ in range(100):
    k, s, n = 3, 3, 16
    U = list(combinations(range(1, n + 1), k))
    F = down_closure(random.sample(U, 4))
    assert all(trace_map(A, k, s) in F for A in F)
    tr = {B for B in F if B[-1] <= 12}
    assert len(F) <= sum(weight(B, n, k, s) for B in tr)
log("(c''/d) random shifted F (k=3,s=3,n=16): B*(F) subset of F, |F| <= sum_{trace} w: OK")

# (e) star of [s] and clique, k=4, s=3
k, s = 4, 3; m = 16
U = universe(k, s)
star = [B for B in U if B[0] <= s]
clique = [B for B in U if B[-1] <= m - 1]
for nm, Fm in [("star", star), ("clique", clique)]:
    assert is_down(Fm, m, k)
    assert not has_partition(set(Fm), k, s)
log(f"(e) star trace |{len(star)}| and clique trace |{len(clique)}| (k=4,s=3) shifted, no partition of [16]: OK")
for n in range(16, 27):
    ws = sum(weight(B, n, k, s) for B in star); wc = sum(weight(B, n, k, s) for B in clique)
    # actual star family size in C([n],4)
    real = sum(1 for A in combinations(range(1, n + 1), 4) if A[0] <= 3)
    assert ws == star_value(n, k, s) == real and wc == comb(15, 4)
    log(f"   n={n}: star weight {ws} = C(n,4)-C(n-3,4) = |star in C([n],4)| ; clique weight {wc}")
open("check_reduction2_log.txt", "w").write("\n".join(out) + "\n")

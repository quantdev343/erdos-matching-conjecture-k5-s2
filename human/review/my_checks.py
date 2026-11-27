"""Independent exact checks for the review of human/PROOF.md (written from scratch)."""
import sys, json
from fractions import Fraction as Fr
from itertools import combinations
from math import comb
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds

def T(n, k): return comb(n, k) - comb(n - 2, k)
def tsat(B, k):
    t = 0
    for i in range(k - 1, -1, -1):
        if B[i] == 2 * k + i + 1: t += 1
        else: break
    return t
def w(B, k, n): t = tsat(B, k); return comb(n - 3 * k + t, t)

# ---------- 1. the stability chain, recomputed with my own lower bounds ----------
def d2(R): return Fr(2 * R - 3 - max(R + 2, 10))
def d3(M):
    b = (1 - Fr(5, 3 * (M - 8))) * (comb(M - 5, 2) - 6)
    a = sum(d2(R) for R in range(9, M)) - (comb(8, 3) - T(9, 3))
    return min(a, b)
def d4(N):
    b = (1 - Fr(7, 4 * (N - 11))) * (comb(N - 6, 3) - 20)
    a = sum(d3(M) for M in range(12, N)) - (comb(11, 4) - T(12, 4))
    return min(a, b)
assert comb(14, 5) - T(15, 5) == 286 and comb(11, 4) - T(12, 4) == 45 and comb(8, 3) - T(9, 3) == 7
# Pascal decomposition used in Prop A / Lemmas
for n in range(16, 60): assert T(n, 5) == T(15, 5) + sum(T(y - 1, 4) for y in range(16, n + 1))
for N in range(13, 60): assert T(N, 4) == T(12, 4) + sum(T(z - 1, 3) for z in range(13, N + 1))
for M in range(10, 60): assert T(M, 3) == T(9, 3) + sum(2 * (v - 1) - 3 for v in range(10, M + 1))
s20 = sum(d4(N) for N in range(15, 20)); s19 = sum(d4(N) for N in range(15, 19))
print('sum d4 15..19 =', s20, float(s20), '; 15..18 =', float(s19))
assert s20 == Fr(196397, 504) and s20 >= 286 and s19 < 286
# analytic monotonicity: every term with N>=16 is >0 (shown in REVIEW by formula); spot check
assert all(d4(N) > 0 for N in range(16, 120))
print('chain ok')

# ---------- 2. Lemma 2 exhaustive: max shifted graph, nu<=2, containing {3,4} ----------
def downsets_brutal(U, k, R, must):
    # enumerate all down-sets of C([R],2) via ILP-free recursion (small R)
    pass
def nu_le2_graph(E):
    # no 3 pairwise disjoint edges
    E = list(E)
    for a, b, c in combinations(E, 3):
        if len(set(a) | set(b) | set(c)) == 6: return False
    return True
def max_H2(R):
    U = list(combinations(range(1, R + 1), 2))
    # shifted graphs are determined by an antichain; enumerate down-sets by recursion over U in
    # reverse-lex order using closure
    best = 0
    idx = {e: i for i, e in enumerate(U)}
    below = {e: [f for f in U if f[0] <= e[0] and f[1] <= e[1]] for e in U}
    seen = set()
    def rec(cur, rest):
        nonlocal best
        key = frozenset(cur)
        if key in seen: return
        seen.add(key)
        if (3, 4) in cur and nu_le2_graph(cur): best = max(best, len(cur))
        if not nu_le2_graph(cur): return
        for e in U:
            if e not in cur:
                new = cur | set(below[e])
                if nu_le2_graph(new): rec(new, None)
    rec(set(), None)
    return best
for R in range(6, 10):
    h = max_H2(R); print('H2(%d)=%d  claimed bound max(R+2,10)=%d' % (R, h, max(R + 2, 10)))
    assert h <= max(R + 2, 10)

# ---------- 3. Theorem B by ILP (own model) for k=2,3,4 several n ----------
def thmB_ilp(k, n):
    m = 3 * k; U = list(combinations(range(1, m + 1), k)); ix = {B: i for i, B in enumerate(U)}
    rows = []; ub = []
    for A in U:  # down-set: x_A <= x_B for B = A lowered by one
        for i in range(k):
            B = list(A); B[i] -= 1
            if B[i] >= 1 and (i == 0 or B[i] > B[i - 1]):
                r = np.zeros(len(U)); r[ix[A]] = 1; r[ix[tuple(B)]] = -1; rows.append(r); ub.append(0)
    full = set(range(1, m + 1))
    for E in combinations(range(1, m + 1), k):
        rest = sorted(full - set(E))
        for Q in combinations(rest, k):
            if Q < E: continue
            P = tuple(sorted(set(rest) - set(Q)))
            if P < Q: continue
            if sum(1 for X in (E, Q, P) if 1 in X and 2 in X) == 0:   # separating only
                r = np.zeros(len(U))
                for X in (E, Q, P): r[ix[X]] = 1
                rows.append(r); ub.append(2)
    lb = np.zeros(len(U)); hb = np.ones(len(U))
    # case B: every member containing 3k meets {1,2}
    for B in U:
        if B[-1] == m and B[0] >= 3: hb[ix[B]] = 0
    c = -np.array([w(B, k, n) for B in U], float)
    res = milp(c, constraints=LinearConstraint(np.array(rows), -np.inf, np.array(ub, float)),
               integrality=np.ones(len(U)), bounds=Bounds(lb, hb))
    return round(-res.fun)
for k, ns in ((2, range(7, 13)), (3, range(10, 16)), (4, (13, 14, 16, 20))):
    for n in ns:
        v = thmB_ilp(k, n); print('Thm B ILP k=%d n=%d: opt %d, T=%d' % (k, n, v, T(n, k))); assert v <= T(n, k)
print('Theorem B ILP checks ok')

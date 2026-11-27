"""Own exact re-check of the n=19 LP-duality certificates (bitmask representation, written from
scratch; does not import check_certs.py).  Proves: for every down-set G of C([15],5) without a
partition triple of [15] separating 1 and 2 and satisfying the leaf fixings,
sum_{B in G} w_19(B) <= floor(bound) <= T(19) = 5440."""
import sys, json
from fractions import Fraction as Fr
from itertools import combinations
from math import comb, floor
k, m = 5, 15
def mask(S): return sum(1 << (x - 1) for x in S)
def elems(M): return [i + 1 for i in range(m) if M >> i & 1]
U = [mask(S) for S in combinations(range(1, m + 1), k)]; Uset = set(U)
def wt(M, n):
    e = elems(M); t = 0
    for i in range(k - 1, -1, -1):
        if e[i] == 2 * k + i + 1: t += 1
        else: break
    return comb(n - m + t, t)
def dominated(Bm, Am):  # B <= A componentwise
    return all(b <= a for b, a in zip(elems(Bm), elems(Am)))
def is_elem_step(Am, Bm):  # B = A with one element lowered by exactly 1
    if bin(Am).count('1') != k or bin(Bm).count('1') != k: return False
    d1 = Am & ~Bm; d2 = Bm & ~Am
    return bin(d1).count('1') == 1 and bin(d2).count('1') == 1 and d1 == d2 << 1
FULL = (1 << m) - 1
def run(fname, expect_leaves):
    d = json.load(open(fname)); n = d['n']; Tn = comb(n, k) - comb(n - 2, k)
    assert sorted(d['leaves']) == sorted(expect_leaves), d['leaves'].keys()
    out = {}
    for name, L in d['leaves'].items():
        f1 = [mask(x) for x in L['fix1']]; f0 = [mask(x) for x in L['fix0']]
        assert (f1, f0) == expect_leaves[name], (name, L['fix1'], L['fix0'])
        r = {B: Fr(wt(B, n)) for B in U}; c = Fr(0)
        for A, B, t in L['shift_mult']:
            A, B, t = mask(A), mask(B), Fr(t); assert t >= 0 and A in Uset and B in Uset and is_elem_step(A, B)
            r[A] -= t; r[B] += t
        for *Ts, t in L['triple_mult']:
            t = Fr(t); Ts = [mask(x) for x in Ts]; assert t >= 0 and all(x in Uset for x in Ts)
            assert Ts[0] | Ts[1] | Ts[2] == FULL and Ts[0] & Ts[1] == 0 and Ts[0] & Ts[2] == 0 and Ts[1] & Ts[2] == 0
            assert all((x & 3) != 3 for x in Ts)     # 1 and 2 in different blocks
            for x in Ts: r[x] -= t
            c += 2 * t
        bnd = c
        for B in U:
            one = any(dominated(B, A) for A in f1); zero = any(dominated(A, B) for A in f0)
            assert not (one and zero)
            bnd += r[B] if one else (0 if zero else max(r[B], Fr(0)))
        out[name] = bnd
        print(f'{fname} {name}: bound = {float(bnd):.6f}, floor = {floor(bnd)}, T = {Tn}, OK = {floor(bnd) <= Tn}')
        assert floor(bnd) <= Tn
    return out
a, b, c = mask((3, 4, 5, 6, 15)), mask((2, 7, 8, 9, 10)), mask((1, 3, 13, 14, 15))
# leaves: B = [a notin G]; A2 = [a in, b notin]; A1a = [a,b in, c notin]; A1b = [a,b,c in] -> exhaustive
run(sys.argv[1], {'A2': ([a], [b]), 'A1a': ([a, b], [c]), 'A1b': ([a, b, c], [])})
run(sys.argv[2], {'B': ([], [a])})
print('n=19 certificates: all four leaves verified; leaves are an exhaustive case split')

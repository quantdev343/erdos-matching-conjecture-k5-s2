"""Decision CNF: "exists down-set G of C([m],k), m=k(s+1), with no (s+1)-partition of [m]
inside G and sum_{B in G} w_n(B) >= T+1".  UNSAT  =>  m(n,k,s) <= T.

PB constraint: generalized totalizer (GTE) with only 'downward' clauses.  Node var o[v] means
"sum of leaves below node >= v".  For children L, R and a in {0}+V_L, b in {0}+V_R:
      l[succ_L(a)] v r[succ_R(b)] v -o[succ_N(a+b)]
i.e. (L < succ_L(a) and R < succ_R(b)) => N < succ_N(a+b), true under the intended semantics,
plus order clauses o[v'] -> o[v] (v < v' consecutive).  Every genuine family extends to a model
of all non-root clauses; the root unit o[T+1] is the cardinality requirement.  Hence
UNSAT => no family of weight >= T+1.  Deterministic output (no randomness, fixed orders).
Usage: python make_cnf.py k s n out.cnf
"""
import sys
from bisect import bisect_right
from emc_model import build, weights, conj_bound, tail_class


class Enc:
    def __init__(self, nv):
        self.nv = nv
        self.clauses = []

    def new(self):
        self.nv += 1
        return self.nv


def gte(enc, leaves, cap):
    nodes = [([min(w, cap)], {min(w, cap): v}) for v, w in leaves]
    while len(nodes) > 1:
        nxt = []
        for i in range(0, len(nodes) - 1, 2):
            nxt.append(merge(enc, nodes[i], nodes[i + 1], cap))
        if len(nodes) % 2:
            nxt.append(nodes[-1])
        nodes = nxt
    return nodes[0]


def merge(enc, L, R, cap):
    VL, ML = L
    VR, MR = R
    vals = sorted({min(a + b, cap) for a in [0] + VL for b in [0] + VR} - {0})
    M = {v: enc.new() for v in vals}
    for i in range(len(vals) - 1):
        enc.clauses.append([-M[vals[i + 1]], M[vals[i]]])
    for ia, a in enumerate([0] + VL):
        la = ML[VL[ia]] if ia < len(VL) else None
        for ib, b in enumerate([0] + VR):
            rb = MR[VR[ib]] if ib < len(VR) else None
            j = bisect_right(vals, a + b)
            if j >= len(vals):
                continue
            cl = [-M[vals[j]]]
            if la is not None:
                cl.append(la)
            if rb is not None:
                cl.append(rb)
            enc.clauses.append(cl)
    return vals, M


_cache = {}


def make(k, s, n, target=None, extra_units=()):
    key = (k, s)
    if key not in _cache:
        _cache[key] = build(k, s)
    sets, idx, impl, parts = _cache[key]
    w = weights(sets, k, s, n)
    T = conj_bound(k, n, s) if target is None else target
    enc = Enc(len(sets))
    for a, b in impl:
        enc.clauses.append([-a, b])
    for P in parts:
        enc.clauses.append([-v for v in P])
    nbase = len(enc.clauses)
    groups = {}
    for i, B in enumerate(sets):
        groups.setdefault(tail_class(B, k, s), []).append((i + 1, w[i]))
    order = sorted(groups, reverse=True)
    acc = gte(enc, groups[order[0]], T + 1)
    for j in order[1:]:
        acc = merge(enc, acc, gte(enc, groups[j], T + 1), T + 1)
    vals, M = acc
    assert vals[-1] == T + 1
    enc.clauses.append([M[T + 1]])
    for u in extra_units:
        enc.clauses.append([u])
    return enc, T, nbase


def write(enc, path, header):
    with open(path, "w", newline="\n") as f:
        f.write(f"c {header}\n")
        f.write(f"p cnf {enc.nv} {len(enc.clauses)}\n")
        for cl in enc.clauses:
            f.write(" ".join(map(str, cl)) + " 0\n")


if __name__ == "__main__":
    k, s, n, out = map(str, sys.argv[1:5])
    k, s, n = int(k), int(s), int(n)
    enc, T, nbase = make(k, s, n)
    write(enc, out, f"EMC k={k} s={s} n={n}: shifted trace model, sum >= {T+1}")
    print(f"k={k} s={s} n={n} T={T} vars={enc.nv} clauses={len(enc.clauses)} (base {nbase})")

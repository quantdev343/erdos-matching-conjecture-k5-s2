"""Write the decision CNF  "exists shifted trace G, no 3-partition of [3k] in G,
sum_{B in G} w_n(B) >= T+1"  where T = conjectured EMC value.  UNSAT <=> EMC holds at (k,n,s=2).

PB constraint encoded by a generalized totalizer (GTE) with ONLY 'downward' clauses:
node variable o[v] intends "sum of leaves below node >= v".  For a node with children L,R and
a in {0}+V_L, b in {0}+V_R the clause
      l[succ_L(a)]  v  r[succ_R(b)]  v  -o[succ_N(a+b)]
says  (L <= a and R <= b)  =>  N < succ_N(a+b), true under the intended semantics; plus the
order clauses o[v'] -> o[v] for consecutive values v < v' (also semantically true).
Hence every real family extends to a satisfying assignment of all non-root clauses, and the
root unit o[T+1] is exactly the cardinality requirement.  (soundness: UNSAT => no family.)
Usage: python make_cnf.py k n out.cnf
"""
import sys
from bisect import bisect_right
from emc_model import build, weights, conj_bound


class Enc:
    def __init__(self, nv):
        self.nv = nv
        self.clauses = []

    def new(self):
        self.nv += 1
        return self.nv


def gte(enc, leaves, cap):
    """leaves: list of (var, weight). returns (values(sorted), {value: var})."""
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
    # order clauses: N >= vals[i+1]  =>  N >= vals[i]   (semantically valid)
    for i in range(len(vals) - 1):
        enc.clauses.append([-M[vals[i + 1]], M[vals[i]]])
    for ia, a in enumerate([0] + VL):
        la = ML[VL[ia]] if ia < len(VL) else None  # succ_L(a)
        for ib, b in enumerate([0] + VR):
            rb = MR[VR[ib]] if ib < len(VR) else None
            s = a + b
            j = bisect_right(vals, s)
            if j >= len(vals):
                continue
            cl = [-M[vals[j]]]
            if la is not None:
                cl.append(la)
            if rb is not None:
                cl.append(rb)
            enc.clauses.append(cl)
    return vals, M


def make(k, n, target=None):
    sets, idx, impl, parts = build(k)
    w = weights(sets, k, n)
    T = conj_bound(k, n) if target is None else target
    enc = Enc(len(sets))
    for a, b in impl:
        enc.clauses.append([-a, b])
    for a, b, c in parts:
        enc.clauses.append([-a, -b, -c])
    nbase = len(enc.clauses)
    # group leaves by tail class (all leaves of a class have equal weight), build a unary
    # totalizer per class, then chain-merge classes from the largest class (weight 1) upward
    m = 3 * k
    def cls(B):
        for i in range(k, 0, -1):
            if B[i - 1] < m - k + i:
                return i
        return 0
    groups = {}
    for i, B in enumerate(sets):
        groups.setdefault(cls(B), []).append((i + 1, w[i]))
    order = sorted(groups, reverse=True)
    acc = gte(enc, groups[order[0]], T + 1)
    for j in order[1:]:
        acc = merge(enc, acc, gte(enc, groups[j], T + 1), T + 1)
    vals, M = acc
    assert vals[-1] == T + 1
    enc.clauses.append([M[T + 1]])
    return enc, T, nbase


if __name__ == "__main__":
    k, n, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    enc, T, nbase = make(k, n)
    with open(out, "w", newline="\r\n") as f:
        f.write(f"c EMC k={k} s=2 n={n}: shifted trace model, sum >= {T+1}\n")
        f.write(f"p cnf {enc.nv} {len(enc.clauses)}\n")
        for cl in enc.clauses:
            f.write(" ".join(map(str, cl)) + " 0\n")
    print(f"k={k} n={n} T={T} vars={enc.nv} clauses={len(enc.clauses)} (base {nbase})")

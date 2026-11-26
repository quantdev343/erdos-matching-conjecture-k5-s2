"""Second own PB encoding (for propagation strength): inputs grouped by equal weight;
each group sorted by a Batcher odd-even merge sorting network (unary count outputs),
then groups combined by value-set merging nodes. Only 'downward' clauses are emitted
(output-true => something about inputs), each of which is TRUE under the intended
semantics  y = [count >= i]  /  N[v] = [min(sum, cap) >= v].  Hence any real x with
sum >= K extends to a model (soundness: UNSAT => no x with sum >= K)."""
from bisect import bisect_right


def oddeven_sort(cnf, xs, FALSE):
    """Return sorted (descending) list of literals; full Batcher network on padded input."""
    n = 1
    while n < len(xs):
        n *= 2
    a = list(xs) + [FALSE] * (n - len(xs))

    def comp(i, j):
        x, y = a[i], a[j]
        if x == FALSE:
            a[i], a[j] = y, FALSE
            return
        if y == FALSE:
            return
        hi, lo = cnf.new(), cnf.new()
        cnf.add([-hi, x, y])   # hi -> x or y
        cnf.add([-lo, x]); cnf.add([-lo, y])  # lo -> x and y
        a[i], a[j] = hi, lo

    # iterative Batcher odd-even mergesort (Knuth 5.3.4 formulation)
    p = 1
    while p < n:
        kk = p
        while kk >= 1:
            for j in range(kk % p, n - kk, 2 * kk):
                for i in range(min(kk, n - j - kk)):
                    if (i + j) // (2 * p) == (i + j + kk) // (2 * p):
                        comp(i + j, i + j + kk)
            kk //= 2
        p *= 2
    out = a[:len(xs)]
    assert FALSE not in out
    return out, len(xs)


def group_node(cnf, lits, w, cap, FALSE):
    srt, m = oddeven_sort(cnf, lits, FALSE)
    # value set {w*i : i=1..m} capped
    node = {}
    for i, y in enumerate(srt, start=1):
        v = min(w * i, cap)
        if v not in node:
            node[v] = y  # for capped duplicates keep smallest i (weakest requirement)
    vals = sorted(node)
    return vals, node


def merge(cnf, L, R, cap):
    VL, ML = L
    VR, MR = R
    vals = sorted({min(a + b, cap) for a in [0] + VL for b in [0] + VR} - {0})
    M = {v: cnf.new() for v in vals}
    for i in range(len(vals) - 1):
        cnf.add([-M[vals[i + 1]], M[vals[i]]])
    for ia, a in enumerate([0] + VL):
        la = ML[VL[ia]] if ia < len(VL) else None
        for ib, b in enumerate([0] + VR):
            rb = MR[VR[ib]] if ib < len(VR) else None
            j = bisect_right(vals, a + b)
            if j >= len(vals):
                continue
            c = [-M[vals[j]]]
            if la is not None:
                c.append(la)
            if rb is not None:
                c.append(rb)
            cnf.add(c)
    return vals, M


def assert_geq2(cnf, terms, K):
    FALSE = cnf.new()
    cnf.add([-FALSE])
    groups = {}
    for lit, w in terms:
        groups.setdefault(w, []).append(lit)
    ws = sorted(groups, reverse=True)  # heaviest (smallest) groups first
    acc = None
    for w in ws:
        g = group_node(cnf, groups[w], w, K, FALSE)
        acc = g if acc is None else merge(cnf, acc, g, K)
    vals, M = acc
    if not vals or vals[-1] < K:
        cnf.add([])
    else:
        cnf.add([M[K]])

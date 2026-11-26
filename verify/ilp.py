"""ILP (HiGHS via scipy.optimize.milp) for
  reduced:  max sum w_n(B) x_B over shifted G in C([3k],k), no partition triple
  direct:   max |F| over shifted F in C([n],k) with no 3 pairwise disjoint members (no trace reduction)
Usage: python ilp.py reduced k n [timelimit]   |  python ilp.py direct k n [timelimit]"""
import sys, time
import numpy as np
from itertools import combinations
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import coo_matrix
from emcv import universe, elementary_shifts, partition_triples, weight, emc_value


def solve(U, obj, pairs, triples, tl):
    idx = {B: i for i, B in enumerate(U)}
    rows, cols, vals, lb, ub = [], [], [], [], []
    r = 0
    for (a, b) in pairs:  # x_a <= x_b  ->  x_a - x_b <= 0
        rows += [r, r]; cols += [idx[a], idx[b]]; vals += [1, -1]; lb.append(-np.inf); ub.append(0); r += 1
    for t in triples:
        for B in t:
            rows.append(r); cols.append(idx[B]); vals.append(1)
        lb.append(-np.inf); ub.append(2); r += 1
    A = coo_matrix((vals, (rows, cols)), shape=(r, len(U))).tocsr()
    c = -np.array(obj, dtype=float)
    t0 = time.time()
    res = milp(c, constraints=LinearConstraint(A, lb, ub), integrality=np.ones(len(U)),
               bounds=Bounds(0, 1), options={"time_limit": tl, "disp": False})
    return res, time.time() - t0


def main():
    mode, k, n = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    tl = float(sys.argv[4]) if len(sys.argv) > 4 else 600
    if mode == "reduced":
        U = universe(k)
        obj = [weight(B, n, k) for B in U]
        triples = partition_triples(k)
    else:
        U = list(combinations(range(1, n + 1), k))
        obj = [1] * len(U)
        S = [frozenset(B) for B in U]
        triples = []
        for i in range(len(U)):
            for j in range(i + 1, len(U)):
                if S[i] & S[j]:
                    continue
                u = S[i] | S[j]
                for l in range(j + 1, len(U)):
                    if not (u & S[l]):
                        triples.append((U[i], U[j], U[l]))
    pairs = [(B, Bp) for B in U for Bp in elementary_shifts(B)]
    res, t = solve(U, obj, pairs, triples, tl)
    dual = getattr(res, "mip_dual_bound", None)
    print(f"{mode} k={k} n={n} status={res.status} ({res.message}) "
          f"opt={-res.fun if res.x is not None else None} dual_bound={-dual if dual is not None else None} "
          f"EMC={emc_value(n,k)} gap={getattr(res,'mip_gap',None)} time={t:.1f}s triples={len(triples)}", flush=True)


if __name__ == "__main__":
    main()

"""HiGHS MILP with lazy constraint generation (row generation), k=4, s=3.
reduced n : max sum w_n(B) x_B, B in C([16],4), x_B <= x_B' (elementary shifts), sum_{B in P} x_B <= 3
            for every partition P of [16] (added lazily; final solution checked against ALL 2627625).
direct n  : NO trace reduction and NO partition lemma: max |F|, F subset C([n],4) shifted, and
            sum <= 3 over EVERY 4 pairwise disjoint members of C([n],4) (all checked at the end).
            For n=17 every 4-matching covers [17] minus one point e, so the 4-matchings are the
            partitions of [17]-{e} (17 * 2627625 of them), enumerated by relabelling.
The final integer solution satisfies all constraints => its value is a lower bound; the MILP optimum of a
relaxation (subset of rows) is an upper bound => equal => optimum. (Solver agreement only, no certificate.)"""
import sys, time
import numpy as np
from itertools import combinations
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import coo_matrix, vstack
from emcv2 import universe, elementary_shifts, partitions, weight, emc_value

def main():
    mode, n = sys.argv[1], int(sys.argv[2]); k, s = 4, 3
    tl = float(sys.argv[3]) if len(sys.argv) > 3 else 3000
    P16 = np.array([[sum(1 << (x - 1) for x in B) for B in P] for P in partitions(k, s)], dtype=np.int64)
    if mode == "reduced":
        U = universe(k, s); obj = np.array([weight(B, n, k, s) for B in U], float)
        mask = {sum(1 << (x - 1) for x in B): i for i, B in enumerate(U)}
        rows = np.vectorize(mask.get)(P16).astype(np.int32)
    else:
        U = list(combinations(range(1, n + 1), k)); obj = np.ones(len(U))
        assert n == 17
        mask = {sum(1 << (x - 1) for x in B): i for i, B in enumerate(U)}
        allrows = []
        for e in range(1, 18):
            lab = [x if x < e else x + 1 for x in range(1, 17)]  # [16] -> [17]-{e}
            relab = {}
            for B in universe(k, s):
                relab[sum(1 << (x - 1) for x in B)] = mask[sum(1 << (lab[x - 1] - 1) for x in B)]
            allrows.append(np.vectorize(relab.get)(P16).astype(np.int32))
        rows = np.concatenate(allrows)
        rows = np.unique(np.sort(rows, axis=1), axis=0)
    N = len(U); idx = {B: i for i, B in enumerate(U)}
    print(f"{mode} n={n}: vars={N} matching/partition rows={len(rows)}", flush=True)
    sp = [(idx[B], idx[Bp]) for B in U for Bp in elementary_shifts(B)]
    r = np.arange(len(sp))
    Ash = coo_matrix((np.r_[np.ones(len(sp)), -np.ones(len(sp))],
                      (np.r_[r, r], np.r_[[a for a, b in sp], [b for a, b in sp]])), shape=(len(sp), N))
    active = np.zeros(len(rows), bool)
    rng = np.random.default_rng(1)
    it = 0; t0 = time.time()
    while True:
        act = rows[active]
        ra = np.repeat(np.arange(len(act)), 4)
        Ap = coo_matrix((np.ones(4 * len(act)), (ra, act.ravel())), shape=(len(act), N))
        A = vstack([Ash, Ap]).tocsr()
        ub = np.r_[np.zeros(len(sp)), 3 * np.ones(len(act))]
        res = milp(-obj, constraints=LinearConstraint(A, -np.inf, ub), integrality=np.ones(N),
                   bounds=Bounds(0, 1), options={"time_limit": tl, "disp": False, "mip_rel_gap": 0})
        x = np.round(res.x).astype(int)
        viol = np.where(x[rows].sum(1) == 4)[0]
        it += 1
        print(f" iter {it}: status={res.status} opt={-res.fun:.0f} active={active.sum()} violated={len(viol)} t={time.time()-t0:.0f}s", flush=True)
        if res.status != 0:
            print(" !! solver not optimal:", res.message); break
        if len(viol) == 0:
            break
        add = viol if len(viol) <= 20000 else rng.choice(viol, 20000, replace=False)
        active[add] = True
    val = int(round(-res.fun))
    # independent recheck of final solution
    F = [U[i] for i in range(N) if x[i]]
    Fs = set(F)
    assert all(C in Fs for B in F for C in elementary_shifts(B))
    assert int(x @ obj) == val
    print(f"RESULT {mode} n={n}: optimum={val} EMC={emc_value(n,k,s)} match={val==emc_value(n,k,s)} |F|={len(F)} "
          f"all {len(rows)} rows satisfied, shifted; time={time.time()-t0:.0f}s", flush=True)

if __name__ == "__main__":
    main()

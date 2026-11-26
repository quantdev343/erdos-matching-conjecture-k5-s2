"""Audit the claimant's CNF files (emc_k{k}_n{n}.cnf/.drat from ../attack/cert.py; directory
$CLAIMANT_DIR, default ../attack/regen) with my own code:
 1. the clauses on the 3003 x-variables are exactly my shift + partition clauses
    (same variable numbering = lexicographic order of combinations), no other clause is
    purely on x-variables except those;
 2. soundness probe of their PB part: for random down-sets G (ignoring the partition
    clauses) with weight >= T+1, CNF-minus-partition-clauses + (x = G) must be SAT,
    and for weight <= T it should be UNSAT (completeness; not needed for soundness);
 3. re-run drat-trim on their .cnf/.drat.
Usage: python audit_claimant.py k n [ntests]"""
import sys, os, random, subprocess, time
from pysat.solvers import Solver
from emcv import universe, weight, emc_value, elementary_shifts
from model import build_base

HERE = os.path.dirname(os.path.abspath(__file__))
CL = os.environ.get("CLAIMANT_DIR", os.path.join(HERE, "..", "attack", "regen"))
# drat-trim binary: $DRAT_TRIM if set, else <repo>/drat-trim/drat-trim (see README)
DRAT = os.environ.get("DRAT_TRIM", os.path.join(HERE, "..", "drat-trim", "drat-trim"))


def read_cnf(p):
    cls = []
    with open(p) as f:
        for line in f:
            if line[0] in "cp":
                continue
            lits = list(map(int, line.split()))
            assert lits[-1] == 0
            cls.append(lits[:-1])
    return cls


def random_downset(U, k, n, target, rnd):
    """Grow a random down-set by adding random minimal-missing sets until weight >= target."""
    G = set()
    w = 0
    cand = list(U)
    rnd.shuffle(cand)
    order = sorted(cand, key=lambda B: sum(B) + rnd.random() * 8)
    for B in order:
        if B in G:
            continue
        # add B together with its down-closure
        stack = [B]
        while stack:
            X = stack.pop()
            if X in G:
                continue
            G.add(X); w += weight(X, n, k)
            stack.extend(elementary_shifts(X))
        if w >= target:
            break
    return G, w


def main():
    k, n = int(sys.argv[1]), int(sys.argv[2])
    nt = int(sys.argv[3]) if len(sys.argv) > 3 else 10
    T = emc_value(n, k)
    p = os.path.join(CL, f"emc_k{k}_n{n}.cnf")
    cls = read_cnf(p)
    U, idx, base, _, _ = build_base(k)
    N = len(U)
    mine = sorted(tuple(sorted(c)) for c in base.clauses)
    theirs_x = sorted(tuple(sorted(c)) for c in cls if all(abs(l) <= N for l in c))
    print(f"[{k},{n}] x-only clauses: mine={len(mine)} theirs={len(theirs_x)} equal={mine == theirs_x}")
    part = set(tuple(sorted(c)) for c in base.clauses if len(c) == 3)
    rest = [c for c in cls if tuple(sorted(c)) not in part]
    rnd = random.Random(99)
    t = time.time()
    res = []
    with Solver(name="cadical195", bootstrap_with=rest) as s:
        for i in range(nt):
            tgt = T + 1 if i % 2 == 0 else rnd.randint(T // 2, T)
            G, w = random_downset(U, k, n, tgt, rnd)
            # trim to exact target band for the completeness probes
            assum = [idx[B] if B in G else -idx[B] for B in U]
            r = s.solve(assumptions=assum)
            res.append((w, r))
            assert r == (w >= T + 1), ("encoding mismatch", w, r)
    print(f"[{k},{n}] PB probes (w, sat): {res}  ok ({time.time()-t:.1f}s)")
    d = os.path.join(CL, f"emc_k{k}_n{n}.drat")
    t = time.time()
    out = subprocess.run([DRAT, p, d, "-t", "20000"], capture_output=True, text=True)
    v = [l for l in out.stdout.splitlines() if l.startswith("s ")]
    print(f"[{k},{n}] my drat-trim re-run on claimant files: {v} ({time.time()-t:.1f}s)", flush=True)


if __name__ == "__main__":
    main()

"""Unreduced (no projection/weights) SAT check at n=17: x_A for all A in C([17],4) (2380 vars),
elementary-shift clauses, partition clauses for the 2627625 partitions of [16] (Lemma 1 only),
cardinality sum x_A >= K via my sorting network (pbenc2, unit weights).
K = 1379 must be SAT (decoded family checked: shifted, no 4 pairwise disjoint), K = 1380 UNSAT + DRAT."""
import os, sys, time, subprocess, hashlib
from itertools import combinations
from pysat.solvers import Solver
from cnfbase import CNF
from pbenc2 import assert_geq2
from emcv2 import elementary_shifts, partitions
HERE = os.path.dirname(os.path.abspath(__file__))
DRAT = os.environ.get("DRAT_TRIM", "drat-trim")
n = 17
U = list(combinations(range(1, n + 1), 4)); idx = {A: i + 1 for i, A in enumerate(U)}
def build(K):
    cnf = CNF(len(U))
    for A in U:
        for Ap in elementary_shifts(A):
            cnf.add([-idx[A], idx[Ap]])
    for P in partitions(4, 3):
        cnf.add([-idx[B] for B in P])
    assert_geq2(cnf, [(idx[A], 1) for A in U], K)
    return cnf
def has4(F):
    F = [frozenset(A) for A in F]
    def rec(st, used, c):
        if c == 4: return True
        for i in range(st, len(F)):
            if not (F[i] & used) and rec(i + 1, used | F[i], c + 1): return True
        return False
    # speed: shifted => only need sets inside [16]? no -- check fully but prune by sorting
    return rec(0, frozenset(), 0)
t = time.time()
cnf = build(1379)
with Solver(name="cadical195", bootstrap_with=cnf.clauses) as S:
    assert S.solve(); mod = set(l for l in S.get_model() if l > 0)
F = [A for A in U if idx[A] in mod]; Fs = set(F)
assert all(C in Fs for A in F for C in elementary_shifts(A))
star = all(A[0] <= 3 for A in F)
print(f"n=17 direct: SAT at 1379, |F|={len(F)}, shifted, all-meet-[3]={star} ({time.time()-t:.0f}s)", flush=True)
if star: print("  (star => no 4 pairwise disjoint trivially, pigeonhole on {1,2,3})", flush=True)
else: print("  has 4-matching:", has4(F), flush=True)
cnf = build(1380); base = os.path.join(HERE, "certs", "direct_n17")
cnf.write_dimacs(base + ".cnf"); t = time.time()
with Solver(name="cadical195", bootstrap_with=cnf.clauses, with_proof=True) as S:
    r = S.solve(); ts = time.time() - t
    if r:
        print("!!! SAT at 1380"); sys.exit()
    with open(base + ".drat", "w") as f:
        for pl in S.get_proof(): f.write(pl + "\n")
t = time.time()
o = subprocess.run([DRAT, base + ".cnf", base + ".drat", "-t", "40000"], capture_output=True, text=True)
open(base + ".drattrim.log", "w").write(o.stdout + o.stderr)
def sha(p):
    h = hashlib.sha256(); f = open(p, "rb")
    for ch in iter(lambda: f.read(1 << 22), b""): h.update(ch)
    return h.hexdigest()
print(f"n=17 direct: UNSAT at 1380 vars={cnf.nv} clauses={len(cnf.clauses)} solve={ts:.0f}s drat-trim {[l for l in o.stdout.splitlines() if l.startswith('s ')]} check={time.time()-t:.0f}s drat_bytes={os.path.getsize(base+'.drat')} sha cnf={sha(base+'.cnf')} drat={sha(base+'.drat')}", flush=True)

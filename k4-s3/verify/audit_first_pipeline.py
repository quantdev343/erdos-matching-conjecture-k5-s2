"""Audit first-pipeline CNFs attack/certs/emc_k4_s3_n{n}.cnf with my code (k=4,s=3):
1. clauses purely on the 1820 x-variables == my shift + partition clauses (lexicographic numbering);
2. PB probes: CNF minus partition clauses + (x = random down-set G) is SAT iff w_n(G) >= T+1 (my weights);
3. header target == my value+1."""
import sys, os, random, time
from pysat.solvers import Solver
from emcv2 import universe, weight, emc_value, elementary_shifts
from model2 import build_base
HERE = os.path.dirname(os.path.abspath(__file__))
CL = os.path.join(os.path.dirname(HERE), "attack", "certs")
def read_cnf(p):
    cls = []; hdr = None
    with open(p) as f:
        for line in f:
            if line[0] == "c": hdr = hdr or line.strip(); continue
            if line[0] == "p": continue
            l = list(map(int, line.split())); assert l[-1] == 0; cls.append(l[:-1])
    return hdr, cls
def random_downset(U, n, target, rnd):
    G = set(); w = 0
    order = sorted(U, key=lambda B: sum(B) + rnd.random() * 10)
    for B in order:
        st = [B]
        while st:
            X = st.pop()
            if X in G: continue
            G.add(X); w += weight(X, n, 4, 3); st.extend(elementary_shifts(X))
        if w >= target: break
    return G, w
n = int(sys.argv[1]); nt = int(sys.argv[2]) if len(sys.argv) > 2 else 12
T = emc_value(n, 4, 3)
hdr, cls = read_cnf(os.path.join(CL, f"emc_k4_s3_n{n}.cnf"))
U, idx, sh, pa = build_base(4, 3); N = len(U)
mine = sorted(tuple(sorted(c)) for c in sh + pa)
theirs = sorted(tuple(sorted(c)) for c in cls if all(abs(l) <= N for l in c))
print(f"[n={n}] header: {hdr} (my T+1={T+1}); x-only clauses mine={len(mine)} theirs={len(theirs)} equal={mine == theirs}", flush=True)
part = set(tuple(sorted(c)) for c in pa)
rest = [c for c in cls if tuple(sorted(c)) not in part]
rnd = random.Random(7 + n); res = []; t = time.time()
with Solver(name="cadical195", bootstrap_with=rest) as s:
    for i in range(nt):
        tgt = [T + 1, T + 2, T + 1, rnd.randint(T // 2, T)][i % 4]
        G, w = random_downset(U, n, tgt, rnd)
        # also probe exactly-T band: remove maximal elements until w <= T when needed
        r = s.solve(assumptions=[idx[B] if B in G else -idx[B] for B in U])
        res.append((w, r)); assert r == (w >= T + 1), ("mismatch", w, r)
    # boundary probes: star (w = T) must be UNSAT, star + one extra maximal set (w > T) SAT
    star = {B for B in U if B[0] <= 3}
    r0 = s.solve(assumptions=[idx[B] if B in star else -idx[B] for B in U])
    ext = [B for B in U if B not in star and all(C in star for C in elementary_shifts(B))][0]
    G = star | {ext}; w = sum(weight(B, n, 4, 3) for B in G)
    r1 = s.solve(assumptions=[idx[B] if B in G else -idx[B] for B in U])
    assert r0 is False and r1 == (w >= T + 1)
print(f"[n={n}] PB probes (w,sat): {res}; star(w={T}) SAT={r0}; star+{ext} (w={w}) SAT={r1}; OK ({time.time()-t:.0f}s)", flush=True)

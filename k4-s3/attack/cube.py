"""Cube-and-conquer for hard instances (k=6, s=2, small n).
Phase 1 (split): adaptive binary tree on trace variables x_B.  A node (cube) is tried with a
wall-clock budget; if not refuted it is split on the next candidate variable whose value is not
already implied (by unit propagation) under the cube.  Candidates: sets B maximising
min(#sets below B, #sets above B) in the componentwise order (balanced splits on a down-set).
Phase 2 (certify): each leaf cube L is written as CNF + unit clauses for L, solved with proof
logging, checked by drat-trim.  Coverage: the leaves are pairwise contradictory and
sum 2^{-|L|} = 1 (checked), so they are exhaustive; UNSAT of all leaves => UNSAT of the CNF.
Usage: python cube.py k s n budget_s [max_depth]"""
import sys, os, time, json, threading, hashlib, subprocess
from itertools import combinations
from fractions import Fraction
from pysat.solvers import Solver
import make_cnf_sn
from emc_model import build

HERE = os.path.dirname(os.path.abspath(__file__))
DRAT = os.environ.get("DRAT_TRIM", "drat-trim")
OUT = os.path.join(HERE, "certs")


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


def candidates(k, s):
    m = k * (s + 1)
    sets = list(combinations(range(1, m + 1), k))
    from math import comb
    # #below(B) for the componentwise order = number of k-sets C <= B; compute by DP-free brute force
    def below(B):
        # count sorted tuples c_1<...<c_k with c_i <= b_i
        cnt = {0: 1}  # last value -> count
        for b in B:
            new = {}
            for last, c in cnt.items():
                for v in range(last + 1, b + 1):
                    new[v] = new.get(v, 0) + c
            cnt = new
        return sum(cnt.values())
    def above(B):
        C = tuple(m + 1 - b for b in reversed(B))
        return below(C)
    sc = [(min(below(B), above(B)), i + 1) for i, B in enumerate(sets)]
    sc.sort(reverse=True)
    return [v for _, v in sc]


def implied_by_order(cube, k, s):
    """variables fixed by the down-set clauses alone: x_B=1 fixes everything below B to 1,
    x_B=0 fixes everything above to 0."""
    sets = build(k, s, with_parts=False)[0]
    out = set()
    for l in cube:
        B = sets[abs(l) - 1]
        for i, C in enumerate(sets):
            if (l > 0 and all(c <= b for b, c in zip(B, C))) or \
               (l < 0 and all(c >= b for b, c in zip(B, C))):
                out.add(i + 1)
    return out


def main():
    k, s, n, budget = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
    maxd = int(sys.argv[5]) if len(sys.argv) > 5 else 12
    clauses, nv, T, nbase, _ = make_cnf_sn.make(k, s, n)
    cand = candidates(k, s)
    S = Solver(name=os.environ.get("CUBE_SOLVER", "g4"), bootstrap_with=clauses)  # phase 1 needs interrupt (unsupported by CaDiCaL in pysat)
    leaves, todo = [], [[]]
    t0 = time.time()
    log = open(os.path.join(HERE, f"cube_k{k}_s{s}_n{n}_log.txt"), "a")
    def L(msg):
        print(msg, flush=True); log.write(msg + "\n"); log.flush()
    L(f"start k={k} s={s} n={n} T={T} vars={nv} clauses={len(clauses)} budget={budget}")
    while todo:
        cube = todo.pop()
        tm = threading.Timer(budget, S.interrupt); tm.start()
        ts = time.time()
        r = S.solve_limited(assumptions=cube, expect_interrupt=True)
        tm.cancel(); S.clear_interrupt()
        dt = time.time() - ts
        if r is True:
            sets = build(k, s, with_parts=False)[0]
            G = [sets[v - 1] for v in S.get_model()[:len(sets)] if v > 0]
            path = os.path.join(OUT, f"emc_k{k}_s{s}_n{n}_SAT_family.json")
            json.dump(G, open(path, "w"))
            L(f"!!! SAT under cube {cube}: trace saved to {path}")
            sys.exit(2)
        if r is False:
            leaves.append(cube)
            L(f"leaf UNSAT depth={len(cube)} {dt:.1f}s cube={cube} (leaves={len(leaves)}, open={len(todo)})")
            continue
        if len(cube) >= maxd:
            L(f"GIVE UP: depth limit at cube={cube}")
            sys.exit(3)
        try:
            ok, implied = S.propagate(assumptions=cube)
            imp = set(abs(l) for l in implied)
        except Exception:
            imp = implied_by_order(cube, k, s)
        v = next(c for c in cand if c not in imp)
        L(f"split depth={len(cube)} on x{v} after {dt:.0f}s timeout")
        todo.append(cube + [-v])
        todo.append(cube + [v])
    # coverage check
    tot = sum(Fraction(1, 2 ** len(c)) for c in leaves)
    for a, b in combinations(leaves, 2):
        assert any(-l in b for l in a), (a, b)
    assert tot == 1
    L(f"all {len(leaves)} cubes UNSAT; coverage ok (pairwise contradictory, sum 2^-|c| = 1); "
      f"{time.time()-t0:.0f}s")
    json.dump(leaves, open(os.path.join(OUT, f"emc_k{k}_s{s}_n{n}_cubes.json"), "w"))
    S.delete()
    # phase 2: certify each leaf
    cnf = os.path.join(OUT, f"emc_k{k}_s{s}_n{n}_sn.cnf")
    make_cnf_sn.write(clauses, nv, cnf, f"EMC k={k} s={s} n={n}: shifted trace model (sortnet), sum >= {T+1}")
    L(f"base cnf sha256={sha(cnf)}")
    for i, cube in enumerate(leaves):
        cl = clauses + [[u] for u in cube]
        lc = os.path.join(OUT, f"emc_k{k}_s{s}_n{n}_cube{i}.cnf")
        make_cnf_sn.write(cl, nv, lc, f"EMC k={k} s={s} n={n} cube {i}: {cube}")
        ts = time.time()
        with Solver(name="cd19", bootstrap_with=cl, with_proof=True) as S2:
            assert S2.solve() is False
            proof = S2.get_proof()
        tsol = time.time() - ts
        dp = lc[:-4] + ".drat"
        with open(dp, "w", newline="\n") as f:
            for line in proof:
                f.write(line.rstrip() + "\n")
        del proof
        ts = time.time()
        res = subprocess.run([DRAT, lc, dp, "-t", "100000"], capture_output=True, text=True)
        ver = "s VERIFIED" in res.stdout
        open(lc[:-4] + ".drattrim.log", "w").write(res.stdout + res.stderr)
        db = os.path.getsize(dp); dsha = sha(dp); csha = sha(lc)
        note = ""
        if db > 200 * 10**6:
            os.remove(dp); note = " drat_deleted(>200MB)"
        os.remove(lc); note += " cube_cnf_deleted(=base cnf + units)"
        L(f"cube {i} {cube}: solve={tsol:.1f}s check={time.time()-ts:.1f}s drat_bytes={db} "
          f"VERIFIED={ver} cnf_sha256={csha} drat_sha256={dsha}{note}")


if __name__ == "__main__":
    main()

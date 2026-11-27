"""Usage: python run_sat2.py k s n [--noproof]
(1) star/clique traces attain the EMC value exactly; (2) SAT at K=value, decoded & re-checked;
(3) UNSAT at K=value+1, DRAT proof (CaDiCaL 1.9.5) checked by drat-trim."""
import sys, os, time, hashlib, subprocess
from math import comb
from pysat.solvers import Solver
from emcv2 import universe, emc_value, star_value
from model2 import build, check_family

HERE = os.path.dirname(os.path.abspath(__file__))
DRAT = os.environ.get("DRAT_TRIM", "drat-trim")
CERT = os.path.join(HERE, "certs")

def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for ch in iter(lambda: f.read(1 << 22), b""):
            h.update(ch)
    return h.hexdigest()

def main():
    k, s, n = map(int, sys.argv[1:4]); proof = "--noproof" not in sys.argv
    m = k * (s + 1)
    val = emc_value(n, k, s)
    U = universe(k, s)
    star = [B for B in U if B[0] <= s]
    clique = [B for B in U if B[-1] <= m - 1]
    ws, wc = check_family(star, k, s, n), check_family(clique, k, s, n)
    assert ws == star_value(n, k, s) and wc == comb(m - 1, k) and max(ws, wc) == val
    line = [f"k={k} s={s} n={n} value={val} star_w={ws} clique_w={wc}"]
    t = time.time()
    _, idx, cnf, info = build(k, s, n, val)
    with Solver(name="cadical195", bootstrap_with=cnf.clauses) as S:
        assert S.solve(), "expected SAT at value"
        mod = set(l for l in S.get_model() if l > 0)
    G = [B for B in U if idx[B] in mod]
    wG = check_family(G, k, s, n)
    assert wG >= val
    kind = "star" if set(G) == set(star) else ("clique" if set(G) == set(clique) else "other")
    line.append(f"SAT@value ok |G|={len(G)} w={wG} decoded={kind} ({time.time()-t:.0f}s)")
    _, idx, cnf, info = build(k, s, n, val + 1)
    base = os.path.join(CERT, f"v_k{k}_s{s}_n{n}")
    cnf.write_dimacs(base + ".cnf")
    t = time.time()
    with Solver(name="cadical195", bootstrap_with=cnf.clauses, with_proof=proof) as S:
        r = S.solve(); ts = time.time() - t
        if r:
            mod = set(l for l in S.get_model() if l > 0)
            G = [B for B in U if idx[B] in mod]
            line.append(f"!!! SAT at value+1: |G|={len(G)} w={check_family(G,k,s,n)}")
            print(" | ".join(line), flush=True); return
        if proof:
            with open(base + ".drat", "w") as f:
                for pl in S.get_proof():
                    f.write(pl + "\n")
    line.append(f"UNSAT@value+1 vars={cnf.nv} clauses={len(cnf.clauses)} shift={info['shift']} parts={info['parts']} solve={ts:.0f}s")
    del cnf
    if proof:
        t = time.time()
        o = subprocess.run([DRAT, base + ".cnf", base + ".drat", "-t", "40000"], capture_output=True, text=True)
        tc = time.time() - t
        open(base + ".drattrim.log", "w").write(o.stdout + o.stderr)
        verdict = [l for l in o.stdout.splitlines() if l.startswith("s ")]
        line.append(f"drat-trim: {verdict} check={tc:.0f}s drat_bytes={os.path.getsize(base+'.drat')}")
        line.append(f"sha256 cnf={sha(base+'.cnf')} drat={sha(base+'.drat')}")
    print(" | ".join(line), flush=True)

if __name__ == "__main__":
    main()

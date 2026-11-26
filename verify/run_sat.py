"""Usage: python run_sat.py k n1 n2 ... [--noproof] [--solver cadical195]
For each n: (1) star family (sets meeting {1,2}) or clique (sets in [3k-1]) checked
feasible with weight == EMC value; (2) SAT at K = value (decoded + re-checked);
(3) UNSAT at K = value+1 with DRAT proof checked by drat-trim."""
import sys, os, time, hashlib, subprocess
from math import comb
from pysat.solvers import Solver
from emcv import universe, emc_value, weight
from model import build, check_family

HERE = os.path.dirname(os.path.abspath(__file__))
# drat-trim binary: $DRAT_TRIM if set, else <repo>/drat-trim/drat-trim (see README)
DRAT = os.environ.get("DRAT_TRIM", os.path.join(HERE, "..", "drat-trim", "drat-trim"))
# output directory: $EMC_OUT (default ./regen); CNF/DRAT are written with CRLF on every platform
CERT = os.environ.get("EMC_OUT", os.path.join(HERE, "regen"))
os.makedirs(CERT, exist_ok=True)


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for ch in iter(lambda: f.read(1 << 20), b""):
            h.update(ch)
    return h.hexdigest()


TAG = ""


def main():
    global TAG
    args = sys.argv[1:]
    proof = "--noproof" not in args
    solver = "cadical195"
    if "--solver" in args:
        solver = args[args.index("--solver") + 1]
    if "--tag" in args:
        TAG = "_" + args[args.index("--tag") + 1]
    enc = int(args[args.index("--enc") + 1]) if "--enc" in args else 1
    nums = [int(a) for a in args if a.isdigit() and a != str(enc) or False]
    nums = [int(a) for i, a in enumerate(args) if a.isdigit() and (i == 0 or args[i-1] != "--enc")]
    k, ns = nums[0], nums[1:]
    for n in ns:
        val = emc_value(n, k)
        U = universe(k)
        star = [B for B in U if B[0] <= 2]
        clique = [B for B in U if B[-1] <= 3 * k - 1]
        ws, wc = check_family(star, k, n), check_family(clique, k, n)
        assert max(ws, wc) == val, (ws, wc, val)
        assert ws == comb(n, k) - comb(n - 2, k)
        line = [f"k={k} n={n} value={val} star_w={ws} clique_w={wc}"]
        # SAT at K = val
        _, idx, cnf, info = build(k, n, val, enc)
        t = time.time()
        with Solver(name=solver, bootstrap_with=cnf.clauses) as s:
            r = s.solve()
            assert r, "expected SAT at K=value"
            mod = set(l for l in s.get_model() if l > 0)
        G = [B for B in U if idx[B] in mod]
        wG = check_family(G, k, n)
        assert wG >= val
        line.append(f"SAT@value ok (|G|={len(G)}, w={wG}, {time.time()-t:.1f}s)")
        # UNSAT at K = val+1
        _, idx, cnf, info = build(k, n, val + 1, enc)
        base = os.path.join(CERT, f"v_k{k}_n{n}" + TAG)
        cnf.write_dimacs(base + ".cnf")
        t = time.time()
        with Solver(name=solver, bootstrap_with=cnf.clauses, with_proof=proof) as s:
            r = s.solve()
            ts = time.time() - t
            if r:
                mod = set(l for l in s.get_model() if l > 0)
                G = [B for B in U if idx[B] in mod]
                line.append(f"!!! SAT at value+1: |G|={len(G)} w={check_family(G,k,n)}")
                print(" | ".join(line), flush=True)
                continue
            if proof:
                with open(base + ".drat", "w", newline="\r\n") as f:
                    for pl in s.get_proof():
                        f.write(pl + "\n")
        line.append(f"UNSAT@value+1 vars={cnf.nv} clauses={len(cnf.clauses)} solve={ts:.1f}s")
        if proof:
            t = time.time()
            out = subprocess.run([DRAT, base + ".cnf", base + ".drat", "-t", "20000"],
                                 capture_output=True, text=True)
            tc = time.time() - t
            with open(base + ".drattrim.log", "w") as f:
                f.write(out.stdout + out.stderr)
            verdict = [l for l in out.stdout.splitlines() if l.startswith("s ")]
            line.append(f"drat-trim: {verdict} check={tc:.1f}s drat_bytes={os.path.getsize(base+'.drat')}")
            line.append(f"sha256 cnf={sha(base+'.cnf')} drat={sha(base+'.drat')}")
        print(" | ".join(line), flush=True)


if __name__ == "__main__":
    main()

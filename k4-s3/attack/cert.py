"""DRAT certificates: for each n write certs/emc_k{k}_s{s}_n{n}.cnf ("weighted sum >= T+1",
T = EMC value), solve with CaDiCaL 1.9.5 (pysat) with proof logging, write .drat, check with
drat-trim.  If SAT: decode, verify independently and save the family (would refute EMC).
Proof files > 200 MB are deleted after hashing (noted in summary).  Usage: python cert.py k s n [n ...]"""
import sys, os, time, hashlib, subprocess, json
from pysat.solvers import Solver
from make_cnf import make, write

HERE = os.path.dirname(os.path.abspath(__file__))
DRAT = os.environ.get("DRAT_TRIM", "drat-trim")
OUT = os.path.join(HERE, "certs")
os.makedirs(OUT, exist_ok=True)
LIMIT = 200 * 10**6


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


args = sys.argv[1:]
SN = "--sn" in args          # sorting-network PB encoding (make_cnf_sn), used for k = 6
args = [a for a in args if a != "--sn"]
k, s = int(args[0]), int(args[1])
for n in map(int, args[2:]):
    base = os.path.join(OUT, f"emc_k{k}_s{s}_n{n}" + ("_sn" if SN else ""))
    cnf = base + ".cnf"
    if SN:
        import make_cnf_sn
        clauses, nv, T, nbase, _ = make_cnf_sn.make(k, s, n)
        make_cnf_sn.write(clauses, nv, cnf, f"EMC k={k} s={s} n={n}: shifted trace model (sortnet), sum >= {T+1}")
        class _E: pass
        enc = _E(); enc.clauses = clauses; enc.nv = nv
    else:
        enc, T, nbase = make(k, s, n)
        write(enc, cnf, f"EMC k={k} s={s} n={n}: shifted trace model, sum >= {T+1}")
    drat = base + ".drat"
    t = time.time()
    with Solver(name="cd19", bootstrap_with=enc.clauses, with_proof=True) as S:
        r = S.solve()
        ts = time.time() - t
        if r:
            from emc_model import build
            sets = build(k, s, with_parts=False)[0]
            G = [sets[v - 1] for v in S.get_model()[:len(sets)] if v > 0]
            with open(base + "_SAT_family.json", "w") as f:
                json.dump(G, f)
            print(f"!!! SAT at k={k} s={s} n={n} T+1={T+1}: trace saved to {base}_SAT_family.json", flush=True)
            sys.exit(2)
        proof = S.get_proof()
    with open(drat, "w", newline="\n") as f:
        for line in proof:
            f.write(line.rstrip() + "\n")
    del proof
    t = time.time()
    res = subprocess.run([DRAT, cnf, drat, "-t", "100000"], capture_output=True, text=True)
    tc = time.time() - t
    verified = "s VERIFIED" in res.stdout
    with open(base + ".drattrim.log", "w") as f:
        f.write(res.stdout + res.stderr)
    db = os.path.getsize(drat)
    dsha = sha(drat)
    note = ""
    if db > LIMIT:
        os.remove(drat)
        note = " drat_deleted(>200MB)"
    line = (f"k={k} s={s} n={n} enc={'sortnet' if SN else 'gte'} T={T} vars={enc.nv} clauses={len(enc.clauses)} solve={ts:.1f}s "
            f"check={tc:.1f}s drat_bytes={db} VERIFIED={verified} "
            f"cnf_sha256={sha(cnf)} drat_sha256={dsha}{note}")
    print(line, flush=True)
    with open(os.path.join(OUT, "summary.txt"), "a") as f:
        f.write(line + "\n")

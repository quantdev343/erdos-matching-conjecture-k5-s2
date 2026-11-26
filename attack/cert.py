"""Produce and check DRAT certificates: for each n, write emc_k{k}_n{n}.cnf, solve with CaDiCaL 1.9.5
(pysat) with proof logging, write emc_k{k}_n{n}.drat, and check it with drat-trim.
Output goes to $EMC_OUT (default: ./regen). Files are written with CRLF line endings on every
platform, which is how the recorded sha256 values were produced.
Usage: python cert.py k n [n ...]"""
import sys, os, time, hashlib, subprocess
from pysat.solvers import Solver
from make_cnf import make

HERE = os.path.dirname(os.path.abspath(__file__))
# drat-trim binary: $DRAT_TRIM if set, else <repo>/drat-trim/drat-trim (see README)
DRAT = os.environ.get("DRAT_TRIM", os.path.join(HERE, "..", "drat-trim", "drat-trim"))
OUT = os.environ.get("EMC_OUT", os.path.join(HERE, "regen"))
os.makedirs(OUT, exist_ok=True)


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


k = int(sys.argv[1])
for n in map(int, sys.argv[2:]):
    enc, T, nbase = make(k, n)
    cnf = os.path.join(OUT, f"emc_k{k}_n{n}.cnf")
    with open(cnf, "w", newline="\r\n") as f:
        f.write(f"c EMC k={k} s=2 n={n}: shifted trace model, sum >= {T+1}\n")
        f.write(f"p cnf {enc.nv} {len(enc.clauses)}\n")
        for cl in enc.clauses:
            f.write(" ".join(map(str, cl)) + " 0\n")
    t = time.time()
    with Solver(name="cd19", bootstrap_with=enc.clauses, with_proof=True) as s:
        r = s.solve()
        ts = time.time() - t
        assert r is False, f"SAT at k={k} n={n}: possible counterexample!"
        proof = s.get_proof()
    drat = os.path.join(OUT, f"emc_k{k}_n{n}.drat")
    with open(drat, "w", newline="\r\n") as f:
        for line in proof:
            f.write(line.rstrip() + "\n")
    del proof
    t = time.time()
    res = subprocess.run([DRAT, cnf, drat, "-t", "100000"], capture_output=True, text=True)
    tc = time.time() - t
    verified = "s VERIFIED" in res.stdout
    with open(os.path.join(OUT, f"emc_k{k}_n{n}.drattrim.log"), "w") as f:
        f.write(res.stdout + res.stderr)
    line = (f"k={k} n={n} T={T} vars={enc.nv} clauses={len(enc.clauses)} solve={ts:.1f}s "
            f"check={tc:.1f}s drat_bytes={os.path.getsize(drat)} VERIFIED={verified} "
            f"cnf_sha256={sha(cnf)} drat_sha256={sha(drat)}")
    print(line, flush=True)
    with open(os.path.join(OUT, "summary.txt"), "a") as f:
        f.write(line + "\n")

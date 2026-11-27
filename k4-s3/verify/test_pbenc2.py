"""Exhaustive tests of pbenc2 (sorting-network + merge): with x fixed, SAT iff sum w x >= K.
Includes a direct test of the Batcher network on all 0/1 inputs."""
import random
from itertools import product
from pysat.solvers import Solver
from cnfbase import CNF
from pbenc2 import assert_geq2, oddeven_sort

random.seed(11)
# sorter test: with inputs fixed, output i can be true only if count >= i, and the
# assignment y_i=[count>=i] together with intended aux values is a model
for m in range(1, 10):
    cnf = CNF(m); F = cnf.new(); cnf.add([-F])
    out, _ = oddeven_sort(cnf, list(range(1, m + 1)), F)
    with Solver(name="minisat22", bootstrap_with=cnf.clauses) as s:
        for xs in product((0, 1), repeat=m):
            c = sum(xs)
            assum = [(i + 1) if v else -(i + 1) for i, v in enumerate(xs)]
            for i, y in enumerate(out, start=1):
                assert s.solve(assumptions=assum + [y]) == (c >= i), (m, xs, i)
print("sorter OK")
nt = 0
for trial in range(500):
    m = random.randint(1, 8)
    ws = [random.choice([1, 1, 1, 2, 2, 3, 7, 28, 84, 462]) for _ in range(m)]
    K = random.randint(1, sum(ws) + 2)
    cnf = CNF(m)
    assert_geq2(cnf, [(i + 1, w) for i, w in enumerate(ws)], K)
    with Solver(name="minisat22", bootstrap_with=cnf.clauses) as s:
        for xs in product((0, 1), repeat=m):
            assum = [(i + 1) if v else -(i + 1) for i, v in enumerate(xs)]
            assert s.solve(assumptions=assum) == (sum(w for w, v in zip(ws, xs) if v) >= K), (ws, K, xs)
            nt += 1
print("pbenc2 OK", nt, "cases")

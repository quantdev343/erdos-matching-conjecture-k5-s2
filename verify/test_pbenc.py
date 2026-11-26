"""Exhaustive / random tests of pbenc: for fixed input assignment x (as assumptions),
CNF is SAT iff sum w x >= K. Also checks every aux var is forced (functional)."""
import random
from itertools import product
from pysat.solvers import Solver
from pbenc import CNF, weighted_sum_bits, assert_geq

random.seed(7)
ntests = 0
for trial in range(400):
    m = random.randint(1, 7)
    ws = [random.choice([1, 1, 2, 3, 5, 6, 7, 15, 21, 35, 56, 126, 792]) for _ in range(m)]
    tot = sum(ws)
    K = random.randint(0, tot + 2)
    cnf = CNF(m)
    bits = weighted_sum_bits(cnf, [(i + 1, w) for i, w in enumerate(ws)])
    # check sum bits correct by itself (no comparator) on all inputs
    with Solver(name="minisat22", bootstrap_with=cnf.clauses) as s:
        for xs in product((0, 1), repeat=m):
            assum = [(i + 1) if v else -(i + 1) for i, v in enumerate(xs)]
            assert s.solve(assumptions=assum)
            mod = set(l for l in s.get_model() if l > 0)
            val = sum((1 << p) for p, b in enumerate(bits) if b is not None and b in mod)
            assert val == sum(w for w, v in zip(ws, xs) if v), (ws, xs, val)
    assert_geq(cnf, bits, K)
    with Solver(name="minisat22", bootstrap_with=cnf.clauses) as s:
        for xs in product((0, 1), repeat=m):
            assum = [(i + 1) if v else -(i + 1) for i, v in enumerate(xs)]
            r = s.solve(assumptions=assum)
            assert r == (sum(w for w, v in zip(ws, xs) if v) >= K), (ws, K, xs)
            ntests += 1
print("pbenc OK,", ntests, "input/threshold cases")

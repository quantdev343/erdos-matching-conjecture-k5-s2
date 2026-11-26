"""Exploratory optimum via weighted MaxSAT (RC2). Not a certificate."""
import sys, time
from pysat.formula import WCNF
from pysat.examples.rc2 import RC2
from emc_model import build, weights, conj_bound

k = int(sys.argv[1]); ns = [int(x) for x in sys.argv[2:]]
sets, idx, impl, parts = build(k)
for n in ns:
    w = weights(sets, k, n)
    wc = WCNF()
    for a, b in impl:
        wc.append([-a, b])
    for a, b, c in parts:
        wc.append([-a, -b, -c])
    for i, wi in enumerate(w):
        wc.append([i + 1], weight=wi)
    t = time.time()
    with RC2(wc, solver='g4', adapt=True, exhaust=True, minz=True) as rc:
        model = rc.compute()
        cost = rc.cost
    opt = sum(w) - cost
    G = [sets[v - 1] for v in model if v > 0]
    print(f"k={k} n={n} opt={opt} conj={conj_bound(k,n)} |G|={len(G)} time={time.time()-t:.1f}s", flush=True)
